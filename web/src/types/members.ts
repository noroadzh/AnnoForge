export type Member = {
  user_id: string;
  email: string;
  role: string;
};

export const MEMBER_ROLES = ["viewer", "annotator", "admin"] as const;
