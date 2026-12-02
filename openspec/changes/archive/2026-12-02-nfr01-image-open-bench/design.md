# Design
`IMAGE_OPEN_BUDGET_MS=3000`; `measureDecodeMs` wraps decode callback. Test uses mock worker + synthetic blob; asserts elapsed < budget. Ops table marks NFR-01 as measured in CI for decode stage.
