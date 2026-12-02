export type LabelItem = {
  id: string;
  name: string;
};

export type LabelSchema = {
  project_id: string;
  version: number;
  definition_json: Record<string, unknown>;
};
