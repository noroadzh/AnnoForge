from pydantic import BaseModel, Field


class AssigneeStat(BaseModel):
    assignee_id: str | None = None
    assignee_email: str | None = None
    count: int


class ProjectStatsOut(BaseModel):
    project_id: str
    total: int
    by_status: dict[str, int] = Field(default_factory=dict)
    by_assignee: list[AssigneeStat] = Field(default_factory=list)
