# Design: web-annotation-autosave

`debounce.ts` schedules a callback after ms, cancellable. AnnotatorPage effect: when `dirty && !readOnly && !loading && !saving && !conflict`, debounce ~800ms then call the same save path as the Save button (canvas export + store.save). Quiet success (no toast spam); toast on conflict/error only.
