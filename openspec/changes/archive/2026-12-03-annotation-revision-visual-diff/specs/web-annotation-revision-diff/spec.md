# web-annotation-revision-diff 规格（delta）

## Purpose

让标注员在图像标注页将某一历史修订与当前画布标注做可视化对比，从而在 Restore 之外理解几何与非几何差异。

## ADDED Requirements

### Requirement: 用户可将选中修订与当前标注对比
The system SHALL allow, on the image annotator that lists annotation revisions, selecting a revision to enter compare mode against the **current canvas annotations**.

#### Scenario: 进入对比
- **WHEN** the user chooses compare for a revision
- **THEN** the UI enters compare mode and computes differences from that revision's items versus current annotations

#### Scenario: 退出对比
- **WHEN** the user exits compare mode
- **THEN** the canvas returns to normal display of the current editing state and does not persist annotations solely because of compare

### Requirement: 几何差异以叠画方式呈现
For `bbox`, `polygon`, and `segmentation`, the system SHALL present in compare mode distinguishable visuals for items only in the revision, only in current, and same-id geometry changes.

#### Scenario: 几何增删改可见
- **WHEN** the revision and current differ in geometric annotations by add, remove, or geometry change
- **THEN** the user can distinguish those three cases via overlay styling (with a short legend or equivalent)

### Requirement: 非几何差异以清单呈现
For non-geometry annotation types, the system SHALL list adds, removes, or content changes in compare mode without requiring canvas overlay.

#### Scenario: 非几何变更出现在清单
- **WHEN** the revision and current differ in non-geometry annotations
- **THEN** the compare UI lists those differing items

### Requirement: Restore 不受对比模式破坏
Existing restore-from-revision behavior SHALL remain available after compare is introduced, with the same success semantics as before (including version increment on successful restore).

#### Scenario: 对比后仍可 Restore
- **WHEN** the user runs Restore from History (after exiting compare or with History still usable)
- **THEN** task annotations update per the existing restore contract
