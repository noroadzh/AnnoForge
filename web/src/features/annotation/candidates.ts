import type { AnnotationDto } from "../../types/annotation";

export function isCandidateAnnotation(dto: Pick<AnnotationDto, "source" | "status">): boolean {
  return dto.source === "model" || dto.status === "candidate";
}
