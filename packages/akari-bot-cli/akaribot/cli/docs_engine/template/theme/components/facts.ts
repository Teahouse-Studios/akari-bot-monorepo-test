/** 组装内置主题的模块与配置说明段落。 */

export type FactSegment = { text: string } | { code: string };

function text(value: string): FactSegment {
  return { text: value };
}

function code(value: string): FactSegment {
  return { code: value };
}

export type FactLabelResolver = (
  key: string,
  params?: Readonly<Record<string, string | number>>,
) => string;

/** 将已替换占位符的文案按反引号拆分为纯文本与代码片段。 */
export function templateSegments(rendered: string): FactSegment[] {
  if (!rendered) {
    return [];
  }
  const segments: FactSegment[] = [];
  const pattern = /`([^`]+)`/g;
  let cursor = 0;
  for (const match of rendered.matchAll(pattern)) {
    const start = match.index ?? 0;
    if (start > cursor) {
      segments.push(text(rendered.slice(cursor, start)));
    }
    segments.push(code(match[1]));
    cursor = start + match[0].length;
  }
  if (cursor < rendered.length) {
    segments.push(text(rendered.slice(cursor)));
  }
  return segments;
}

export interface ConfigLocationOptions {
  table: string;
  file?: string;
  globalFile?: string | false;
}

function stripSecretSuffix(name: string): string {
  if (name === "secret") {
    return "config";
  }
  return name.endsWith("_secret") ? name.slice(0, -"_secret".length) : name;
}

export function isSecretTableName(table: string): boolean {
  const name = table.trim();
  return name === "secret" || name.endsWith("_secret");
}

export function configLocationText(
  props: ConfigLocationOptions,
  resolveLabel: FactLabelResolver,
): string {
  const rawTable = props.table.trim();
  if (!rawTable) {
    return "";
  }
  const isSecret = isSecretTableName(rawTable);
  const base = stripSecretSuffix(rawTable);
  const file = (props.file ?? "").trim() || `config/${base}.toml`;
  if (isSecret) {
    return resolveLabel("gen_config_secret", {
      table: rawTable,
      secret: rawTable,
      file,
    });
  }
  const globalFile =
    props.globalFile === false
      ? ""
      : (typeof props.globalFile === "string" ? props.globalFile.trim() : "") ||
        `config/global/${base}.global.toml`;
  const key = globalFile ? "gen_config_public" : "gen_config_public_no_global";
  return resolveLabel(key, {
    table: rawTable,
    secret: rawTable,
    file,
    global_file: globalFile,
  });
}

export function configInstanceText(
  props: { table?: string; instance?: string },
  resolveLabel: FactLabelResolver,
): string {
  const instance = (props.instance ?? "").trim();
  if (!instance) {
    return "";
  }
  const rawTable = (props.table ?? "").trim();
  const base = rawTable ? stripSecretSuffix(rawTable) : `bot_${instance}`;
  return resolveLabel("gen_config_instance", { instance, base });
}

export interface DataFacts {
  tables?: string | string[];
  model?: string;
  list?: boolean;
}

export function tableNames(tables?: string | string[]): string[] {
  if (!tables) {
    return [];
  }
  const items = Array.isArray(tables) ? tables : tables.split(",");
  return items.map((item) => item.trim()).filter(Boolean);
}

export function dataSegments(
  props: DataFacts,
  resolveLabel: FactLabelResolver,
): FactSegment[] {
  const tables = tableNames(props.tables);
  if (!tables.length) {
    return templateSegments(resolveLabel("gen_data_none"));
  }
  const model = (props.model ?? "").trim() || "database/models.py";
  if (props.list === false) {
    return templateSegments(
      resolveLabel("gen_data_count", { count: tables.length, model }),
    );
  }
  const declaration = `owned_tables = [${tables.map((table) => `"${table}"`).join(", ")}]`;
  return templateSegments(
    resolveLabel("gen_data_list", { declaration, model }),
  );
}

export function aliasNames(names?: string | string[]): string[] {
  return tableNames(names);
}
