<script setup lang="ts">
import { computed } from "vue";
import { useData } from "vitepress";

import DocHint from "./DocHint.vue";
import { configInstanceText, configLocationText, isSecretTableName } from "./facts";
import {
  useGeneratedLabels,
  type BundledConfigField,
  type BundledConfigTable,
} from "./generated";

interface AkariThemeConfig {
  akari?: {
    generated?: {
      packages?: Record<string, { facts?: { config?: BundledConfigTable[] } }>;
    };
  };
}

type HintKind = "detail" | "tip" | "rule" | "limit";
interface FieldHint {
  label?: string;
  kind?: HintKind;
  text: string;
}
type FieldNoteInput = string | FieldHint;

const props = withDefaults(
  defineProps<{
    table: string;
    file?: string;
    globalFile?: string | false;
    instance?: string;
    notes?: Record<string, FieldNoteInput>;
    hints?: FieldNoteInput[];
  }>(),
  {
    globalFile: undefined,
  },
);

function normalizeHint(input?: FieldNoteInput): FieldHint | undefined {
  if (!input) return undefined;
  if (typeof input === "string") {
    const text = input.trim();
    return text ? { kind: "detail", text } : undefined;
  }
  const text = input.text?.trim() ?? "";
  if (!text) return undefined;
  return {
    label: input.label,
    kind: input.kind ?? "detail",
    text,
  };
}

function noteFor(fieldName: string): FieldHint | undefined {
  const notes = props.notes;
  if (!notes) return undefined;
  return normalizeHint(notes[fieldName]);
}

const tableHints = computed<FieldHint[]>(() =>
  (props.hints ?? [])
    .map(normalizeHint)
    .filter((item): item is FieldHint => Boolean(item)),
);
const { site } = useData();
const { label } = useGeneratedLabels();

const isSecretTable = computed(() => isSecretTableName(props.table.trim()));
const secretBadge = computed(() =>
  label("gen_secret").replace(/^[（(]|[)）]$/g, ""),
);
const locationHint = computed(() =>
  [
    configLocationText(
      { table: props.table, file: props.file, globalFile: props.globalFile },
      label,
    ),
    configInstanceText({ table: props.table, instance: props.instance }, label),
  ]
    .filter(Boolean)
    .join("\n"),
);

const table = computed<BundledConfigTable | undefined>(() => {
  const config = (site.value.themeConfig ?? {}) as AkariThemeConfig;
  const packages = config.akari?.generated?.packages ?? {};
  for (const pkg of Object.values(packages)) {
    const match = (pkg.facts?.config ?? []).find((item) => item.table === props.table);
    if (match) {
      return match;
    }
  }
  return undefined;
});

const fields = computed(() => table.value?.fields ?? []);

function fieldMarkers(field: BundledConfigField): string {
  const markers: string[] = [];
  if (field.required) {
    markers.push(label("gen_required"));
  }
  if (field.secret) {
    markers.push(label("gen_secret"));
  }
  return markers.join("");
}

function hasDefault(field: BundledConfigField): boolean {
  return field.default !== undefined && field.default !== null;
}

function formatDefault(field: BundledConfigField): string {
  const value = field.default;
  if (typeof value === "boolean") {
    return label(value ? "gen_true" : "gen_false");
  }
  if (typeof value === "string") {
    return value === "" ? '""' : value;
  }
  if (typeof value === "object") {
    return JSON.stringify(value);
  }
  return String(value);
}
</script>

<template>
  <section class="config-fields" :aria-label="label('gen_aria_config_fields')">
    <p v-if="!table" class="generated-hint">
      {{ label("gen_missing_config", { table: props.table }) }}
    </p>
    <p v-else-if="!fields.length" class="generated-hint">{{ label("gen_empty_config") }}</p>
    <template v-else>
      <div class="config-fields__header">
        <code class="config-fields__table">{{ props.table }}</code>
        <span v-if="isSecretTable" class="config-fields__secret-badge">{{
          secretBadge
        }}</span>
        <DocHint
          v-if="locationHint"
          kind="detail"
          :label="label('gen_config_location')"
          :text="locationHint"
        />
      </div>
      <div class="generated-table">
        <table>
          <thead>
            <tr>
              <th>{{ label("gen_field") }}</th>
              <th>{{ label("gen_type") }}</th>
              <th>{{ label("gen_default") }}</th>
              <th>
                <span class="config-fields__comment-header">
                  <span>{{ label("gen_comment") }}</span>
                  <DocHint
                    v-for="(hint, idx) in tableHints"
                    :key="idx"
                    :label="hint.label"
                    :kind="hint.kind"
                    :text="hint.text"
                  />
                </span>
              </th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="field in fields" :key="field.name">
              <td>
                <code>{{ field.name }}</code>
                <span v-if="fieldMarkers(field)" class="config-fields__flag">{{ fieldMarkers(field) }}</span>
              </td>
              <td><code>{{ field.type }}</code></td>
              <td>
                <code v-if="hasDefault(field)">{{ formatDefault(field) }}</code>
                <span v-else>{{ label("gen_placeholder") }}</span>
              </td>
              <td>
                {{ field.comment || "" }}
                <DocHint
                  v-if="noteFor(field.name)"
                  :label="noteFor(field.name)!.label"
                  :kind="noteFor(field.name)!.kind"
                  :text="noteFor(field.name)!.text"
                />
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </template>
  </section>
</template>
