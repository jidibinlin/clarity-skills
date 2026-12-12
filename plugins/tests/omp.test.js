import { describe, expect, test } from 'bun:test';
import { readFile } from 'node:fs/promises';
import { resolve } from 'node:path';

const outdir = process.env.CLARITY_PLUGIN_BUILD || resolve(import.meta.dir, '../dist');
const rulePath = resolve(outdir, 'clarity-communication-style.md');
const sourcePath = resolve(import.meta.dir, '../../rules/communication-style.md');

function parseRule(raw) {
  const match = raw.match(/^---\n([\s\S]*?)\n---\n([\s\S]*)$/);
  if (!match) return null;
  const frontmatter = Object.fromEntries(
    match[1]
      .split('\n')
      .map(line => line.trim())
      .filter(Boolean)
      .map(line => {
        const idx = line.indexOf(':');
        return [line.slice(0, idx).trim(), line.slice(idx + 1).trim()];
      }),
  );
  return { frontmatter, body: match[2] };
}

describe('OMP communication rule', () => {
  test('emits an alwaysApply native rule with no TTSR or agent restrictions', async () => {
    const raw = await readFile(rulePath, 'utf8');
    const parsed = parseRule(raw);
    expect(parsed).not.toBeNull();
    expect(parsed.frontmatter).toEqual({ alwaysApply: 'true' });
  });

  test('embeds the full communication-style body with the non-trigger notice and no XML wrapper', async () => {
    const [raw, source] = await Promise.all([
      readFile(rulePath, 'utf8'),
      readFile(sourcePath, 'utf8'),
    ]);
    const parsed = parseRule(raw);
    expect(parsed.body).toStartWith(
      'Apply the following communication rules throughout this session.\n' +
      'This block does not start any other Clarity workflow.\n\n',
    );
    expect(parsed.body.trimEnd()).toEndWith(source.trim());
    expect(raw).not.toContain('<clarity-communication-style');
  });
});
