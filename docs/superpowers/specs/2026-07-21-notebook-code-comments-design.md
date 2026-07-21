# Notebook code comments design

## Objective

Improve the readability of `partB_DQN_cleaned.ipynb` with intentional lowercase comments while preserving its code, markdown, outputs, experiment design and visual style.

## Commenting policy

- Add two to five comments to substantial code cells containing algorithms, training loops, checkpoint/resume logic, aggregation, model selection or multi-step plotting.
- Leave short imports, constant declarations, simple displays and one-purpose calls lightly commented or uncommented.
- Explain intent, safeguards and non-obvious reasoning rather than restating syntax.
- Keep comments lowercase, concise and directly above the code they describe.
- Remove or rewrite duplicated, obvious, malformed or joined comments.

## Scope and safeguards

Only Python comment lines may change. Executable code, cell order, markdown, notebook outputs and metadata must remain unchanged. Verification will compare every code cell after stripping comment-only lines, compile all code cells, validate the notebook JSON, check lowercase comment text and enforce the two-to-five target for substantial cells where comments are useful.

The temporary specification and test/build helpers will be removed before the final commit so the workspace returns to the user-requested five visible items.
