# Design: web-llm-preference-ui

Task `meta_json`: `{ prompt, response_a, response_b }`. Annotation: single human `preference_pair` with `{ a_ref: "response_a", b_ref: "response_b", chosen }`. UI replaces previous human preference_pair on change (keep model candidates until accept/discard). Creating task via ProjectDetail form when modality=llm_preference.
