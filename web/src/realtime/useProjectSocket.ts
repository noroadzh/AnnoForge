import { useEffect } from "react";
import { getToken } from "../api/http";
import {
  connectProjectSocket,
  type ProjectEvent,
} from "./projectSocket";

export function useProjectSocket(
  projectId: string | undefined,
  onEvent: (event: ProjectEvent) => void,
  enabled = true,
): void {
  useEffect(() => {
    if (!enabled || !projectId) return;
    const token = getToken();
    if (!token) return;

    const conn = connectProjectSocket(token, projectId, { onEvent });
    return () => conn.close();
  }, [projectId, onEvent, enabled]);
}
