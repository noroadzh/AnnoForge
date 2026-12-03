import { Canvas, FabricImage, Point, Polygon, Polyline, Rect } from "fabric";
import type { AnnotationDto, BBoxPayload, PolygonPayload } from "../../types/annotation";
import type { DiffKind } from "./annotationDiff";
import { styleForDiffKind } from "./annotationDiff";
import { isCandidateAnnotation } from "./candidates";
import {
  isBBoxPayload,
  isPolygonPayload,
  payloadFromPolygonPoints,
  payloadFromRect,
  polygonPointsFromPayload,
  rectPropsFromPayload,
} from "./ShapeSerializer";
import { clampZoom, computeFitZoom } from "./viewport";

const LABEL_KEY = "annLabelId";
const ID_KEY = "annId";
const SOURCE_KEY = "annSource";
const STATUS_KEY = "annStatus";
const MODEL_KEY = "annModel";
const TYPE_KEY = "annType";

export type AnnotatorTool =
  | "bbox"
  | "polygon"
  | "segmentation"
  | "select"
  | "pan"
  | "mask";

function styleFor(
  dto: Pick<AnnotationDto, "source" | "status"> & { ann_type?: string },
): {
  fill: string;
  stroke: string;
  strokeDashArray?: number[];
} {
  if (isCandidateAnnotation(dto)) {
    return {
      fill: "rgba(250, 140, 22, 0.2)",
      stroke: "#fa8c16",
      strokeDashArray: [6, 4],
    };
  }
  if (dto.ann_type === "segmentation") {
    return {
      fill: "rgba(82, 196, 26, 0.25)",
      stroke: "#52c41a",
    };
  }
  return {
    fill: "rgba(24, 144, 255, 0.2)",
    stroke: "#1890ff",
  };
}

function isAnnoRect(obj: unknown): obj is Rect {
  return obj instanceof Rect && (obj as Rect).get(TYPE_KEY) === "bbox";
}

function isAnnoPolygon(obj: unknown): obj is Polygon {
  if (!(obj instanceof Polygon)) return false;
  const t = (obj as Polygon).get(TYPE_KEY);
  return t === "polygon" || t === "segmentation";
}

function isPolyDrawTool(tool: AnnotatorTool): boolean {
  return tool === "polygon" || tool === "segmentation";
}

export class CanvasController {
  private canvas: Canvas;
  private tool: AnnotatorTool = "bbox";
  private drawingBbox = false;
  private originX = 0;
  private originY = 0;
  private draftRect: Rect | null = null;
  private draftPoints: Array<{ x: number; y: number }> = [];
  private draftLine: Polyline | null = null;
  private panning = false;
  private lastPan: { x: number; y: number } | null = null;
  private imageSize = { w: 800, h: 600 };
  private getLabelId: () => string;
  private onChange: () => void;
  private onKeyDown: (e: KeyboardEvent) => void;

  constructor(
    element: HTMLCanvasElement,
    opts: { getLabelId: () => string; onChange: () => void },
  ) {
    this.canvas = new Canvas(element, {
      selection: true,
      preserveObjectStacking: true,
    });
    this.getLabelId = opts.getLabelId;
    this.onChange = opts.onChange;
    this.bindEvents();
    this.onKeyDown = (e: KeyboardEvent) => this.handleKey(e);
    window.addEventListener("keydown", this.onKeyDown);
  }

  dispose(): void {
    window.removeEventListener("keydown", this.onKeyDown);
    this.canvas.dispose();
  }

  /** Pixel size of the loaded background image (before fit zoom). */
  getImageSize(): { w: number; h: number } {
    return { ...this.imageSize };
  }

  setTool(tool: AnnotatorTool): void {
    this.cancelPolygonDraft();
    this.tool = tool;
    const drawing = tool === "bbox" || isPolyDrawTool(tool);
    const panning = tool === "pan";
    const masking = tool === "mask";
    this.canvas.selection = tool === "select";
    this.canvas.defaultCursor = panning
      ? "grab"
      : drawing || masking
        ? "crosshair"
        : "default";
    this.canvas.forEachObject((obj) => {
      const selectable = tool === "select";
      obj.selectable = selectable;
      obj.evented = selectable;
    });
    this.canvas.discardActiveObject();
    this.canvas.requestRenderAll();
  }

  /** @deprecated use setTool */
  setDrawMode(enabled: boolean): void {
    this.setTool(enabled ? "bbox" : "select");
  }

  async setBackgroundImage(source: string | ImageBitmap): Promise<void> {
    let img: FabricImage;
    if (typeof source === "string") {
      img = await FabricImage.fromURL(source, { crossOrigin: "anonymous" });
    } else {
      const el = document.createElement("canvas");
      el.width = source.width;
      el.height = source.height;
      const ctx = el.getContext("2d");
      if (!ctx) {
        source.close();
        throw new Error("2d context unavailable");
      }
      ctx.drawImage(source, 0, 0);
      source.close();
      img = new FabricImage(el);
    }
    const w = img.width || 800;
    const h = img.height || 600;
    this.imageSize = { w, h };
    img.set({ selectable: false, evented: false, originX: "left", originY: "top" });
    this.canvas.setDimensions({ width: w, height: h });
    this.canvas.backgroundImage = img;
    this.canvas.setViewportTransform([1, 0, 0, 1, 0, 0]);
    this.canvas.setZoom(1);
    this.canvas.requestRenderAll();
  }

  fitToView(): void {
    const el = this.canvas.getElement();
    const parent = el.parentElement;
    const viewW = parent?.clientWidth || this.canvas.getWidth();
    const viewH = Math.max(parent?.clientHeight || 0, 400);
    const { w: iw, h: ih } = this.imageSize;
    this.canvas.setDimensions({ width: viewW, height: viewH });
    const zoom = computeFitZoom(viewW, viewH, iw, ih);
    this.canvas.setZoom(zoom);
    const vpt = this.canvas.viewportTransform;
    if (vpt) {
      vpt[4] = (viewW - iw * zoom) / 2;
      vpt[5] = (viewH - ih * zoom) / 2;
      this.canvas.setViewportTransform(vpt);
    }
    this.canvas.requestRenderAll();
  }

  loadFromItems(items: AnnotationDto[]): void {
    const bg = this.canvas.backgroundImage;
    const vpt = this.canvas.viewportTransform?.slice() as number[] | undefined;
    const zoom = this.canvas.getZoom();
    this.canvas.clear();
    if (bg) {
      this.canvas.backgroundImage = bg;
    }
    for (const item of items) {
      const style = styleFor(item);
      if (item.ann_type === "bbox" && isBBoxPayload(item.payload)) {
        const props = rectPropsFromPayload(item.payload);
        const rect = new Rect({
          ...props,
          ...style,
          strokeWidth: 2,
          objectCaching: false,
        });
        this.tagObject(rect, item);
        this.canvas.add(rect);
      } else if (
        (item.ann_type === "polygon" || item.ann_type === "segmentation") &&
        isPolygonPayload(item.payload)
      ) {
        const points = polygonPointsFromPayload(item.payload);
        const poly = new Polygon(points, {
          ...style,
          strokeWidth: 2,
          objectCaching: false,
          left: 0,
          top: 0,
          originX: "left",
          originY: "top",
          lockScalingX: true,
          lockScalingY: true,
        });
        this.tagObject(poly, item);
        this.canvas.add(poly);
      }
    }
    if (vpt) {
      this.canvas.setViewportTransform(vpt as [number, number, number, number, number, number]);
      this.canvas.setZoom(zoom);
    }
    this.setTool(this.tool);
    this.canvas.requestRenderAll();
  }

  /** Read-only overlay for revision-vs-current compare mode. */
  loadDiffOverlay(
    items: Array<AnnotationDto & { diffKind: DiffKind }>,
  ): void {
    const bg = this.canvas.backgroundImage;
    const vpt = this.canvas.viewportTransform?.slice() as number[] | undefined;
    const zoom = this.canvas.getZoom();
    this.canvas.clear();
    if (bg) {
      this.canvas.backgroundImage = bg;
    }
    for (const item of items) {
      const style = styleForDiffKind(item.diffKind);
      if (item.ann_type === "bbox" && isBBoxPayload(item.payload)) {
        const props = rectPropsFromPayload(item.payload);
        const rect = new Rect({
          ...props,
          ...style,
          strokeWidth: 2,
          objectCaching: false,
          selectable: false,
          evented: false,
        });
        this.tagObject(rect, item);
        this.canvas.add(rect);
      } else if (
        (item.ann_type === "polygon" || item.ann_type === "segmentation") &&
        isPolygonPayload(item.payload)
      ) {
        const points = polygonPointsFromPayload(item.payload);
        const poly = new Polygon(points, {
          ...style,
          strokeWidth: 2,
          objectCaching: false,
          left: 0,
          top: 0,
          originX: "left",
          originY: "top",
          selectable: false,
          evented: false,
          lockScalingX: true,
          lockScalingY: true,
        });
        this.tagObject(poly, item);
        this.canvas.add(poly);
      }
    }
    if (vpt) {
      this.canvas.setViewportTransform(
        vpt as [number, number, number, number, number, number],
      );
      this.canvas.setZoom(zoom);
    }
    this.canvas.selection = false;
    this.canvas.defaultCursor = "default";
    this.canvas.discardActiveObject();
    this.canvas.requestRenderAll();
  }

  exportItems(): AnnotationDto[] {
    const out: AnnotationDto[] = [];
    for (const obj of this.canvas.getObjects()) {
      if (isAnnoRect(obj)) {
        out.push(this.exportRect(obj));
      } else if (isAnnoPolygon(obj)) {
        const dto = this.exportPolygon(obj);
        if (dto) out.push(dto);
      }
    }
    return out;
  }

  deleteActive(): void {
    if (isPolyDrawTool(this.tool) && this.draftPoints.length) {
      this.cancelPolygonDraft();
      return;
    }
    const active = this.canvas.getActiveObjects();
    if (!active.length) return;
    active.forEach((obj) => this.canvas.remove(obj));
    this.canvas.discardActiveObject();
    this.canvas.requestRenderAll();
    this.onChange();
  }

  private tagObject(
    obj: Rect | Polygon,
    item: Pick<AnnotationDto, "id" | "label_id" | "source" | "status" | "model_name" | "ann_type">,
  ): void {
    obj.set(TYPE_KEY, item.ann_type);
    obj.set(LABEL_KEY, item.label_id);
    obj.set(SOURCE_KEY, item.source ?? "human");
    obj.set(STATUS_KEY, item.status ?? "draft");
    if (item.model_name) obj.set(MODEL_KEY, item.model_name);
    if (item.id) obj.set(ID_KEY, item.id);
  }

  private exportRect(rect: Rect): AnnotationDto {
    const payload: BBoxPayload = payloadFromRect({
      left: rect.left ?? 0,
      top: rect.top ?? 0,
      width: rect.width ?? 0,
      height: rect.height ?? 0,
      scaleX: rect.scaleX,
      scaleY: rect.scaleY,
    });
    return {
      id: rect.get(ID_KEY) as string | undefined,
      label_id: String(rect.get(LABEL_KEY) ?? ""),
      ann_type: "bbox",
      payload,
      status: String(rect.get(STATUS_KEY) ?? "draft"),
      source: String(rect.get(SOURCE_KEY) ?? "human"),
      model_name: (rect.get(MODEL_KEY) as string | undefined) ?? null,
    };
  }

  private exportPolygon(poly: Polygon): AnnotationDto | null {
    const left = poly.left ?? 0;
    const top = poly.top ?? 0;
    const raw = (poly.points || []).map((p) => ({
      x: p.x + left,
      y: p.y + top,
    }));
    const payload = payloadFromPolygonPoints(raw);
    if (!payload) return null;
    const annType = String(poly.get(TYPE_KEY) ?? "polygon");
    return {
      id: poly.get(ID_KEY) as string | undefined,
      label_id: String(poly.get(LABEL_KEY) ?? ""),
      ann_type: annType === "segmentation" ? "segmentation" : "polygon",
      payload,
      status: String(poly.get(STATUS_KEY) ?? "draft"),
      source: String(poly.get(SOURCE_KEY) ?? "human"),
      model_name: (poly.get(MODEL_KEY) as string | undefined) ?? null,
    };
  }

  private handleKey(e: KeyboardEvent): void {
    const tag = (e.target as HTMLElement)?.tagName;
    if (tag === "INPUT" || tag === "TEXTAREA") return;
    if (!isPolyDrawTool(this.tool)) return;
    if (e.key === "Escape") {
      this.cancelPolygonDraft();
      e.preventDefault();
    } else if (e.key === "Enter") {
      this.finishPolygon();
      e.preventDefault();
    }
  }

  private cancelPolygonDraft(): void {
    if (this.draftLine) {
      this.canvas.remove(this.draftLine);
      this.draftLine = null;
    }
    this.draftPoints = [];
    this.canvas.requestRenderAll();
  }

  private refreshDraftLine(): void {
    if (this.draftLine) {
      this.canvas.remove(this.draftLine);
      this.draftLine = null;
    }
    if (this.draftPoints.length < 2) {
      this.canvas.requestRenderAll();
      return;
    }
    this.draftLine = new Polyline(this.draftPoints, {
      fill: "transparent",
      stroke: "#1890ff",
      strokeWidth: 2,
      selectable: false,
      evented: false,
      objectCaching: false,
      strokeDashArray: [4, 4],
    });
    this.canvas.add(this.draftLine);
    this.canvas.requestRenderAll();
  }

  private finishPolygon(): void {
    const payload: PolygonPayload | null = payloadFromPolygonPoints(this.draftPoints);
    const annType = this.tool === "segmentation" ? "segmentation" : "polygon";
    this.cancelPolygonDraft();
    if (!payload) return;
    const style = styleFor({ source: "human", status: "draft", ann_type: annType });
    const poly = new Polygon(polygonPointsFromPayload(payload), {
      ...style,
      strokeWidth: 2,
      objectCaching: false,
      left: 0,
      top: 0,
      originX: "left",
      originY: "top",
      lockScalingX: true,
      lockScalingY: true,
      selectable: false,
      evented: false,
    });
    this.tagObject(poly, {
      label_id: this.getLabelId() || "unlabeled",
      ann_type: annType,
      source: "human",
      status: "draft",
    });
    this.canvas.add(poly);
    this.canvas.requestRenderAll();
    this.onChange();
  }

  private bindEvents(): void {
    this.canvas.on("mouse:wheel", (opt) => {
      const e = opt.e as WheelEvent;
      e.preventDefault();
      e.stopPropagation();
      const delta = e.deltaY;
      let zoom = this.canvas.getZoom();
      zoom *= 0.999 ** delta;
      zoom = clampZoom(zoom);
      this.canvas.zoomToPoint(new Point(e.offsetX, e.offsetY), zoom);
    });

    this.canvas.on("mouse:down", (opt) => {
      const e = opt.e as MouseEvent;
      if (this.tool === "pan") {
        this.panning = true;
        this.lastPan = { x: e.clientX, y: e.clientY };
        this.canvas.defaultCursor = "grabbing";
        return;
      }
      if (this.tool === "bbox") {
        const p = this.canvas.getScenePoint(opt.e);
        this.drawingBbox = true;
        this.originX = p.x;
        this.originY = p.y;
        const style = styleFor({ source: "human", status: "draft", ann_type: "bbox" });
        this.draftRect = new Rect({
          left: p.x,
          top: p.y,
          width: 0,
          height: 0,
          ...style,
          strokeWidth: 2,
          selectable: false,
          evented: false,
          objectCaching: false,
        });
        this.tagObject(this.draftRect, {
          label_id: this.getLabelId() || "unlabeled",
          ann_type: "bbox",
          source: "human",
          status: "draft",
        });
        this.canvas.add(this.draftRect);
        return;
      }
      if (isPolyDrawTool(this.tool)) {
        const p = this.canvas.getScenePoint(opt.e);
        if (opt.e instanceof MouseEvent && opt.e.detail >= 2) {
          this.finishPolygon();
          return;
        }
        this.draftPoints.push({ x: p.x, y: p.y });
        this.refreshDraftLine();
      }
    });

    this.canvas.on("mouse:move", (opt) => {
      const e = opt.e as MouseEvent;
      if (this.tool === "pan" && this.panning && this.lastPan) {
        const dx = e.clientX - this.lastPan.x;
        const dy = e.clientY - this.lastPan.y;
        this.canvas.relativePan(new Point(dx, dy));
        this.lastPan = { x: e.clientX, y: e.clientY };
        return;
      }
      if (this.tool === "bbox" && this.drawingBbox && this.draftRect) {
        const p = this.canvas.getScenePoint(opt.e);
        const left = Math.min(p.x, this.originX);
        const top = Math.min(p.y, this.originY);
        const width = Math.abs(p.x - this.originX);
        const height = Math.abs(p.y - this.originY);
        this.draftRect.set({ left, top, width, height });
        this.canvas.requestRenderAll();
      }
    });

    this.canvas.on("mouse:up", () => {
      if (this.tool === "pan") {
        this.panning = false;
        this.lastPan = null;
        this.canvas.defaultCursor = "grab";
        return;
      }
      if (this.tool === "bbox" && this.drawingBbox && this.draftRect) {
        this.drawingBbox = false;
        const w = this.draftRect.width ?? 0;
        const h = this.draftRect.height ?? 0;
        if (w < 3 || h < 3) {
          this.canvas.remove(this.draftRect);
        } else {
          this.draftRect.set({ selectable: false, evented: false });
          this.onChange();
        }
        this.draftRect = null;
      }
    });

    this.canvas.on("object:modified", () => this.onChange());
  }
}
