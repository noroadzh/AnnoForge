import { Canvas, FabricImage, Rect } from "fabric";
import type { AnnotationDto } from "../../types/annotation";
import { isCandidateAnnotation } from "./candidates";
import { payloadFromRect, rectPropsFromPayload } from "./ShapeSerializer";

const LABEL_KEY = "annLabelId";
const ID_KEY = "annId";
const SOURCE_KEY = "annSource";
const STATUS_KEY = "annStatus";
const MODEL_KEY = "annModel";

function isAnnoRect(obj: unknown): obj is Rect {
  return obj instanceof Rect && Boolean((obj as Rect).get(LABEL_KEY));
}

function styleFor(dto: Pick<AnnotationDto, "source" | "status">): {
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
  return {
    fill: "rgba(24, 144, 255, 0.2)",
    stroke: "#1890ff",
  };
}

export class CanvasController {
  private canvas: Canvas;
  private drawing = false;
  private originX = 0;
  private originY = 0;
  private draft: Rect | null = null;
  private drawMode = true;
  private getLabelId: () => string;
  private onChange: () => void;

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
  }

  dispose(): void {
    this.canvas.dispose();
  }

  setDrawMode(enabled: boolean): void {
    this.drawMode = enabled;
    this.canvas.selection = !enabled;
    this.canvas.defaultCursor = enabled ? "crosshair" : "default";
    this.canvas.forEachObject((obj) => {
      obj.selectable = !enabled;
      obj.evented = !enabled;
    });
    this.canvas.requestRenderAll();
  }

  async setBackgroundImage(url: string): Promise<void> {
    const img = await FabricImage.fromURL(url, { crossOrigin: "anonymous" });
    const w = img.width || 800;
    const h = img.height || 600;
    img.set({ selectable: false, evented: false, originX: "left", originY: "top" });
    this.canvas.setDimensions({ width: w, height: h });
    this.canvas.backgroundImage = img;
    this.canvas.requestRenderAll();
  }

  loadFromItems(items: AnnotationDto[]): void {
    const bg = this.canvas.backgroundImage;
    this.canvas.clear();
    if (bg) {
      this.canvas.backgroundImage = bg;
    }
    for (const item of items) {
      if (item.ann_type !== "bbox") continue;
      const props = rectPropsFromPayload(item.payload);
      const style = styleFor(item);
      const rect = new Rect({
        ...props,
        ...style,
        strokeWidth: 2,
        objectCaching: false,
      });
      rect.set(LABEL_KEY, item.label_id);
      rect.set(SOURCE_KEY, item.source ?? "human");
      rect.set(STATUS_KEY, item.status ?? "draft");
      if (item.model_name) rect.set(MODEL_KEY, item.model_name);
      if (item.id) rect.set(ID_KEY, item.id);
      this.canvas.add(rect);
    }
    this.setDrawMode(this.drawMode);
    this.canvas.requestRenderAll();
  }

  exportItems(): AnnotationDto[] {
    return this.canvas
      .getObjects()
      .filter(isAnnoRect)
      .map((rect) => {
        const payload = payloadFromRect({
          left: rect.left ?? 0,
          top: rect.top ?? 0,
          width: rect.width ?? 0,
          height: rect.height ?? 0,
          scaleX: rect.scaleX,
          scaleY: rect.scaleY,
        });
        const id = rect.get(ID_KEY) as string | undefined;
        const model = rect.get(MODEL_KEY) as string | undefined;
        return {
          id,
          label_id: String(rect.get(LABEL_KEY) ?? ""),
          ann_type: "bbox" as const,
          payload,
          status: String(rect.get(STATUS_KEY) ?? "draft"),
          source: String(rect.get(SOURCE_KEY) ?? "human"),
          model_name: model ?? null,
        };
      });
  }

  deleteActive(): void {
    const active = this.canvas.getActiveObjects();
    if (!active.length) return;
    active.forEach((obj) => this.canvas.remove(obj));
    this.canvas.discardActiveObject();
    this.canvas.requestRenderAll();
    this.onChange();
  }

  private bindEvents(): void {
    this.canvas.on("mouse:down", (opt) => {
      if (!this.drawMode) return;
      const p = this.canvas.getScenePoint(opt.e);
      this.drawing = true;
      this.originX = p.x;
      this.originY = p.y;
      const style = styleFor({ source: "human", status: "draft" });
      this.draft = new Rect({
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
      this.draft.set(LABEL_KEY, this.getLabelId() || "unlabeled");
      this.draft.set(SOURCE_KEY, "human");
      this.draft.set(STATUS_KEY, "draft");
      this.canvas.add(this.draft);
    });

    this.canvas.on("mouse:move", (opt) => {
      if (!this.drawing || !this.draft) return;
      const p = this.canvas.getScenePoint(opt.e);
      const left = Math.min(p.x, this.originX);
      const top = Math.min(p.y, this.originY);
      const width = Math.abs(p.x - this.originX);
      const height = Math.abs(p.y - this.originY);
      this.draft.set({ left, top, width, height });
      this.canvas.requestRenderAll();
    });

    this.canvas.on("mouse:up", () => {
      if (!this.drawing || !this.draft) return;
      this.drawing = false;
      const w = this.draft.width ?? 0;
      const h = this.draft.height ?? 0;
      if (w < 3 || h < 3) {
        this.canvas.remove(this.draft);
      } else {
        this.draft.set({ selectable: !this.drawMode, evented: !this.drawMode });
        this.onChange();
      }
      this.draft = null;
    });

    this.canvas.on("object:modified", () => this.onChange());
  }
}
