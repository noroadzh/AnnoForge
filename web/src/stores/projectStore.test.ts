import { beforeEach, describe, expect, it, vi } from "vitest";

vi.mock("../api/projects", () => ({
  listProjects: vi.fn(),
  getProject: vi.fn(),
  createProject: vi.fn(),
  archiveProject: vi.fn(),
  deleteProject: vi.fn(),
}));

import * as projectsApi from "../api/projects";
import { useProjectStore } from "./projectStore";

describe("projectStore", () => {
  beforeEach(() => {
    useProjectStore.setState({
      items: [],
      current: null,
      error: null,
      loading: false,
    });
    vi.clearAllMocks();
  });

  it("create prepends to list", async () => {
    const project = {
      id: "p1",
      name: "Demo",
      description: "",
      status: "active",
    };
    vi.mocked(projectsApi.createProject).mockResolvedValue(project);
    await useProjectStore.getState().create("Demo");
    expect(useProjectStore.getState().items[0]).toEqual(project);
  });

  it("archive removes from list", async () => {
    useProjectStore.setState({
      items: [
        { id: "p1", name: "A", description: "", status: "active" },
        { id: "p2", name: "B", description: "", status: "active" },
      ],
      current: { id: "p1", name: "A", description: "", status: "active" },
    });
    vi.mocked(projectsApi.archiveProject).mockResolvedValue({
      id: "p1",
      name: "A",
      description: "",
      status: "archived",
    });
    await useProjectStore.getState().archive("p1");
    expect(useProjectStore.getState().items.map((p) => p.id)).toEqual(["p2"]);
    expect(useProjectStore.getState().current).toBeNull();
  });

  it("remove deletes from list", async () => {
    useProjectStore.setState({
      items: [
        { id: "p1", name: "A", description: "", status: "active" },
        { id: "p2", name: "B", description: "", status: "active" },
      ],
      current: { id: "p1", name: "A", description: "", status: "active" },
    });
    vi.mocked(projectsApi.deleteProject).mockResolvedValue(undefined);
    await useProjectStore.getState().remove("p1");
    expect(useProjectStore.getState().items.map((p) => p.id)).toEqual(["p2"]);
    expect(useProjectStore.getState().current).toBeNull();
  });
});
