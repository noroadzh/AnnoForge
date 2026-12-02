import { beforeEach, describe, expect, it, vi } from "vitest";

vi.mock("../api/projects", () => ({
  listProjects: vi.fn(),
  getProject: vi.fn(),
  createProject: vi.fn(),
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
});
