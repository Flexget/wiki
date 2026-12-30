---
title: export-schema
description: Save the configuration schema for your editor.
---

# flexget export-schema

Writes a [JSON schema](https://json-schema.org/) that describes the configuration format. Many editors can use it to complete plugin names and mark mistakes in `config.yml` as you type.

```bash
flexget export-schema -o flexget-schema.json
```

## Arguments

<!-- options: export-schema -->

| Argument | Description |
| --- | --- |
| `-o, --output-file OUTPUT_FILE` | Write the exported schema to the given file. |

<!-- /options -->
