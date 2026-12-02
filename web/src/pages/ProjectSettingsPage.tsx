import {
  Alert,
  Button,
  Form,
  Input,
  Modal,
  Popconfirm,
  Select,
  Space,
  Table,
  Tabs,
  Typography,
  message,
} from "antd";
import { useEffect, useState } from "react";
import { Link, useNavigate, useParams } from "react-router-dom";
import {
  cocoFilename,
  downloadBlob,
  downloadJson,
  exportFilename,
  fetchAnnotationExport,
  fetchCocoExport,
  fetchPreferencesExport,
  fetchVocZip,
  fetchYoloExport,
  fetchYoloZip,
  preferencesFilename,
  vocZipFilename,
  yoloFilename,
  yoloZipFilename,
} from "../api/export";
import { ApiError } from "../api/http";
import {
  extractAnnotationTypes,
  extractLabels,
  getLabelSchema,
  mergeAnnotationTypesDefinition,
  mergeLabelsDefinition,
  putLabelSchema,
} from "../api/labelSchema";
import { listAuditEvents, type AuditEvent } from "../api/audit";
import {
  addMember,
  listMembers,
  removeMember,
  updateMemberRole,
} from "../api/members";
import { getProject } from "../api/projects";
import type { LabelItem } from "../types/labelSchema";
import { MEMBER_ROLES, type Member } from "../types/members";
import { canAdmin as roleIsAdmin } from "../features/auth/roles";
import { useAuthStore } from "../stores/authStore";
import { useProjectStore } from "../stores/projectStore";

export function ProjectSettingsPage() {
  const { projectId = "" } = useParams();
  const navigate = useNavigate();
  const me = useAuthStore((s) => s.user);
  const archiveProject = useProjectStore((s) => s.archive);
  const removeProject = useProjectStore((s) => s.remove);
  const [projectName, setProjectName] = useState("");
  const [loadError, setLoadError] = useState<string | null>(null);

  const [members, setMembers] = useState<Member[]>([]);
  const [membersLoading, setMembersLoading] = useState(false);
  const [addOpen, setAddOpen] = useState(false);
  const [adding, setAdding] = useState(false);

  const [labels, setLabels] = useState<LabelItem[]>([]);
  const [annotationTypes, setAnnotationTypes] = useState<string[]>([]);
  const [definition, setDefinition] = useState<Record<string, unknown>>({});
  const [schemaVersion, setSchemaVersion] = useState(0);
  const [schemaLoading, setSchemaLoading] = useState(false);
  const [savingLabels, setSavingLabels] = useState(false);

  const [exporting, setExporting] = useState(false);
  const [exportingCoco, setExportingCoco] = useState(false);
  const [exportingYolo, setExportingYolo] = useState(false);
  const [exportingYoloZip, setExportingYoloZip] = useState(false);
  const [exportingVocZip, setExportingVocZip] = useState(false);
  const [exportingPreferences, setExportingPreferences] = useState(false);
  const [archiving, setArchiving] = useState(false);
  const [deleting, setDeleting] = useState(false);
  const [auditEvents, setAuditEvents] = useState<AuditEvent[]>([]);
  const [auditLoading, setAuditLoading] = useState(false);

  const myRole = members.find((m) => m.user_id === me?.id)?.role ?? null;
  const isAdmin = roleIsAdmin(myRole);

  async function refreshMembers() {
    setMembersLoading(true);
    try {
      setMembers(await listMembers(projectId));
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Failed to load members");
    } finally {
      setMembersLoading(false);
    }
  }

  async function refreshSchema() {
    setSchemaLoading(true);
    try {
      const schema = await getLabelSchema(projectId);
      setDefinition(schema.definition_json ?? {});
      setLabels(extractLabels(schema.definition_json ?? {}));
      setAnnotationTypes(extractAnnotationTypes(schema.definition_json ?? {}));
      setSchemaVersion(schema.version);
    } catch (e) {
      if (e instanceof ApiError && e.status === 404) {
        setDefinition({});
        setLabels([]);
        setAnnotationTypes([]);
        setSchemaVersion(0);
      } else {
        message.error(e instanceof ApiError ? e.message : "Failed to load label schema");
      }
    } finally {
      setSchemaLoading(false);
    }
  }

  async function refreshAudit() {
    setAuditLoading(true);
    try {
      setAuditEvents(await listAuditEvents(projectId));
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Failed to load audit log");
    } finally {
      setAuditLoading(false);
    }
  }

  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const project = await getProject(projectId);
        if (cancelled) return;
        setProjectName(project.name);
        setLoadError(null);
      } catch (e) {
        if (!cancelled) {
          setLoadError(e instanceof Error ? e.message : "Failed to load project");
        }
      }
    })();
    void refreshMembers();
    void refreshSchema();
    return () => {
      cancelled = true;
    };
  }, [projectId]);

  useEffect(() => {
    if (!isAdmin) {
      setAuditEvents([]);
      return;
    }
    void refreshAudit();
  }, [projectId, isAdmin]);

  async function onAddMember(values: { email: string; role: string }) {
    setAdding(true);
    try {
      await addMember(projectId, values);
      message.success("Member added");
      setAddOpen(false);
      await refreshMembers();
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Add member failed");
    } finally {
      setAdding(false);
    }
  }

  async function onRoleChange(userId: string, role: string) {
    try {
      await updateMemberRole(projectId, userId, role);
      message.success("Role updated");
      await refreshMembers();
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Update role failed");
    }
  }

  async function onRemove(userId: string) {
    try {
      await removeMember(projectId, userId);
      message.success("Member removed");
      await refreshMembers();
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Remove failed");
    }
  }

  async function onSaveLabels() {
    setSavingLabels(true);
    try {
      const cleaned = labels.filter((l) => l.id.trim().length > 0);
      const types = annotationTypes.map((t) => t.trim()).filter(Boolean);
      let next = mergeLabelsDefinition(definition, cleaned);
      next = mergeAnnotationTypesDefinition(next, types);
      const saved = await putLabelSchema(projectId, next);
      setDefinition(saved.definition_json ?? next);
      setLabels(extractLabels(saved.definition_json ?? next));
      setAnnotationTypes(extractAnnotationTypes(saved.definition_json ?? next));
      setSchemaVersion(saved.version);
      message.success("Label schema saved");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Save labels failed");
    } finally {
      setSavingLabels(false);
    }
  }

  async function onExport() {
    setExporting(true);
    try {
      const data = await fetchAnnotationExport(projectId);
      downloadJson(exportFilename(projectId), data);
      message.success("Export downloaded");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Export failed");
    } finally {
      setExporting(false);
    }
  }

  async function onExportCoco() {
    setExportingCoco(true);
    try {
      const data = await fetchCocoExport(projectId);
      downloadJson(cocoFilename(projectId), data);
      message.success("COCO export downloaded");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "COCO export failed");
    } finally {
      setExportingCoco(false);
    }
  }

  async function onExportYolo() {
    setExportingYolo(true);
    try {
      const data = await fetchYoloExport(projectId);
      downloadJson(yoloFilename(projectId), data);
      message.success("YOLO export downloaded");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "YOLO export failed");
    } finally {
      setExportingYolo(false);
    }
  }

  async function onExportYoloZip() {
    setExportingYoloZip(true);
    try {
      const blob = await fetchYoloZip(projectId);
      downloadBlob(yoloZipFilename(projectId), blob);
      message.success("YOLO zip downloaded");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "YOLO zip failed");
    } finally {
      setExportingYoloZip(false);
    }
  }

  async function onExportVocZip() {
    setExportingVocZip(true);
    try {
      const blob = await fetchVocZip(projectId);
      downloadBlob(vocZipFilename(projectId), blob);
      message.success("VOC zip downloaded");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "VOC zip failed");
    } finally {
      setExportingVocZip(false);
    }
  }

  async function onExportPreferences() {
    setExportingPreferences(true);
    try {
      const data = await fetchPreferencesExport(projectId);
      downloadJson(preferencesFilename(projectId), data);
      message.success("Preferences export downloaded");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Preferences export failed");
    } finally {
      setExportingPreferences(false);
    }
  }

  async function onArchive() {
    setArchiving(true);
    try {
      await archiveProject(projectId);
      message.success("Project archived");
      navigate("/projects");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Archive failed");
    } finally {
      setArchiving(false);
    }
  }

  async function onDelete() {
    setDeleting(true);
    try {
      await removeProject(projectId);
      message.success("Project deleted");
      navigate("/projects");
    } catch (e) {
      message.error(e instanceof ApiError ? e.message : "Delete failed");
    } finally {
      setDeleting(false);
    }
  }

  if (loadError) {
    return (
      <Space direction="vertical">
        <Link to="/projects">← Projects</Link>
        <Alert type="error" message={loadError} showIcon />
      </Space>
    );
  }

  return (
    <Space direction="vertical" size="large" style={{ width: "100%" }}>
      <div>
        <Link to={`/projects/${projectId}`}>← {projectName || "Project"}</Link>
        <Typography.Title level={3} style={{ margin: "8px 0 0" }}>
          Project settings
        </Typography.Title>
      </div>

      <Tabs
        items={[
          {
            key: "members",
            label: "Members",
            children: (
              <Space direction="vertical" style={{ width: "100%" }} size="middle">
                {!isAdmin ? (
                  <Alert
                    type="info"
                    showIcon
                    message="Only admins can add or change members"
                  />
                ) : null}
                {isAdmin ? (
                  <Button type="primary" onClick={() => setAddOpen(true)}>
                    Add member
                  </Button>
                ) : null}
                <Table
                  rowKey="user_id"
                  loading={membersLoading}
                  dataSource={members}
                  pagination={false}
                  columns={[
                    { title: "Email", dataIndex: "email" },
                    {
                      title: "Role",
                      dataIndex: "role",
                      render: (role: string, row: Member) =>
                        isAdmin ? (
                          <Select
                            value={role}
                            style={{ width: 140 }}
                            options={MEMBER_ROLES.map((r) => ({ value: r, label: r }))}
                            onChange={(value) => void onRoleChange(row.user_id, value)}
                          />
                        ) : (
                          role
                        ),
                    },
                    ...(isAdmin
                      ? [
                          {
                            title: "Actions",
                            key: "actions",
                            render: (_: unknown, row: Member) => (
                              <Popconfirm
                                title="Remove this member?"
                                disabled={row.user_id === me?.id}
                                onConfirm={() => void onRemove(row.user_id)}
                              >
                                <Button
                                  danger
                                  size="small"
                                  disabled={row.user_id === me?.id}
                                >
                                  Remove
                                </Button>
                              </Popconfirm>
                            ),
                          },
                        ]
                      : []),
                  ]}
                />
              </Space>
            ),
          },
          {
            key: "labels",
            label: "Labels",
            children: (
              <Space direction="vertical" style={{ width: "100%" }} size="middle">
                <Typography.Text type="secondary">
                  Schema version {schemaVersion}.
                  {isAdmin ? " Edit label id/name then save." : " Read-only for non-admins."}{" "}
                  Image segmentation uses polygon approximation (`ann_type` segmentation).
                </Typography.Text>
                {!isAdmin ? (
                  <Alert type="info" showIcon message="Only admins can edit the label schema" />
                ) : null}
                <Typography.Text strong>Allowed modalities / annotation types</Typography.Text>
                <Input
                  disabled={!isAdmin}
                  placeholder="e.g. image,video,text (empty = all allowed)"
                  value={annotationTypes.join(",")}
                  onChange={(e) =>
                    setAnnotationTypes(
                      e.target.value
                        .split(",")
                        .map((s) => s.trim())
                        .filter(Boolean),
                    )
                  }
                />
                <Table
                  rowKey={(_, index) => String(index)}
                  loading={schemaLoading}
                  dataSource={labels}
                  pagination={false}
                  columns={[
                    {
                      title: "id",
                      dataIndex: "id",
                      render: (value: string, _: LabelItem, index: number) =>
                        isAdmin ? (
                          <Input
                            value={value}
                            onChange={(e) => {
                              const next = [...labels];
                              next[index] = { ...next[index], id: e.target.value };
                              setLabels(next);
                            }}
                          />
                        ) : (
                          value
                        ),
                    },
                    {
                      title: "name",
                      dataIndex: "name",
                      render: (value: string, _: LabelItem, index: number) =>
                        isAdmin ? (
                          <Input
                            value={value}
                            onChange={(e) => {
                              const next = [...labels];
                              next[index] = { ...next[index], name: e.target.value };
                              setLabels(next);
                            }}
                          />
                        ) : (
                          value
                        ),
                    },
                    ...(isAdmin
                      ? [
                          {
                            title: "",
                            key: "del",
                            width: 80,
                            render: (_: unknown, __: LabelItem, index: number) => (
                              <Button
                                size="small"
                                danger
                                onClick={() =>
                                  setLabels(labels.filter((_, i) => i !== index))
                                }
                              >
                                Remove
                              </Button>
                            ),
                          },
                        ]
                      : []),
                  ]}
                />
                {isAdmin ? (
                  <Space>
                    <Button
                      onClick={() =>
                        setLabels([...labels, { id: "", name: "" }])
                      }
                    >
                      Add label
                    </Button>
                    <Button
                      type="primary"
                      loading={savingLabels}
                      onClick={() => void onSaveLabels()}
                    >
                      Save schema
                    </Button>
                  </Space>
                ) : null}
              </Space>
            ),
          },
          {
            key: "export",
            label: "Export",
            children: (
              <Space direction="vertical">
                <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
                  Download project annotations as JSON from the export API.
                </Typography.Paragraph>
                <Space wrap>
                  <Button type="primary" loading={exporting} onClick={() => void onExport()}>
                    Download annotations JSON
                  </Button>
                  <Button loading={exportingCoco} onClick={() => void onExportCoco()}>
                    Download COCO JSON
                  </Button>
                  <Button loading={exportingYolo} onClick={() => void onExportYolo()}>
                    Download YOLO labels JSON
                  </Button>
                  <Button loading={exportingYoloZip} onClick={() => void onExportYoloZip()}>
                    Download YOLO labels ZIP
                  </Button>
                  <Button loading={exportingVocZip} onClick={() => void onExportVocZip()}>
                    Download VOC annotations ZIP
                  </Button>
                  <Button
                    loading={exportingPreferences}
                    onClick={() => void onExportPreferences()}
                  >
                    Download preferences JSON
                  </Button>
                </Space>
              </Space>
            ),
          },
          {
            key: "audit",
            label: "Audit",
            children: (
              <Space direction="vertical" style={{ width: "100%" }} size="middle">
                {!isAdmin ? (
                  <Alert type="info" showIcon message="Only admins can view the audit log" />
                ) : (
                  <>
                    <Space>
                      <Typography.Text type="secondary">
                        Sensitive actions for this project (newest first).
                      </Typography.Text>
                      <Button size="small" onClick={() => void refreshAudit()} loading={auditLoading}>
                        Refresh
                      </Button>
                    </Space>
                    <Table
                      rowKey="id"
                      loading={auditLoading}
                      dataSource={auditEvents}
                      pagination={{ pageSize: 20 }}
                      columns={[
                        {
                          title: "When",
                          dataIndex: "created_at",
                          render: (v: string) => new Date(v).toLocaleString(),
                        },
                        { title: "Action", dataIndex: "action" },
                        {
                          title: "Actor",
                          dataIndex: "actor_email",
                          render: (email: string | null, row: AuditEvent) =>
                            email || row.actor_id.slice(0, 8),
                        },
                      ]}
                    />
                  </>
                )}
              </Space>
            ),
          },
          {
            key: "danger",
            label: "Danger",
            children: (
              <Space direction="vertical">
                <Typography.Paragraph type="secondary" style={{ marginBottom: 0 }}>
                  Archiving hides the project from the default project list. Admins only.
                </Typography.Paragraph>
                <Popconfirm
                  title="Archive this project?"
                  description="It will no longer appear in the default project list."
                  disabled={!isAdmin}
                  onConfirm={() => void onArchive()}
                >
                  <Button danger loading={archiving} disabled={!isAdmin}>
                    Archive project
                  </Button>
                </Popconfirm>
                <Typography.Paragraph type="secondary" style={{ marginBottom: 0, marginTop: 16 }}>
                  Permanently deletes the project, tasks, and annotations. Cannot be undone.
                </Typography.Paragraph>
                <Popconfirm
                  title="Delete this project permanently?"
                  description="Tasks, annotations, memberships, and schema will be removed."
                  disabled={!isAdmin}
                  onConfirm={() => void onDelete()}
                >
                  <Button danger type="primary" loading={deleting} disabled={!isAdmin}>
                    Delete project
                  </Button>
                </Popconfirm>
              </Space>
            ),
          },
        ]}
      />

      <Modal
        title="Add member"
        open={addOpen}
        onCancel={() => setAddOpen(false)}
        footer={null}
        destroyOnHidden
      >
        <Form
          layout="vertical"
          initialValues={{ role: "annotator" }}
          onFinish={(values) => void onAddMember(values)}
        >
          <Form.Item
            name="email"
            label="Email"
            rules={[{ required: true, type: "email" }]}
          >
            <Input />
          </Form.Item>
          <Form.Item name="role" label="Role" rules={[{ required: true }]}>
            <Select options={MEMBER_ROLES.map((r) => ({ value: r, label: r }))} />
          </Form.Item>
          <Button type="primary" htmlType="submit" block loading={adding}>
            Add
          </Button>
        </Form>
      </Modal>
    </Space>
  );
}
