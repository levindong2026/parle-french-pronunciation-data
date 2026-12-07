export function parseLabels(input) {
  const labels = input.split(/[\s,;|]+/u).filter(Boolean).map((token) => {
    const paired = (token.startsWith('/') && token.endsWith('/')) ||
      (token.startsWith('[') && token.endsWith(']'));
    return (paired ? token.slice(1, -1) : token).normalize('NFC');
  });
  return [...new Set(labels.filter(Boolean))];
}

export function compareLabels(labels, chart) {
  const byLabel = new Map(chart.map((row) => [row.label, row]));
  const requested = new Set(labels);
  return {
    matches: labels.filter((label) => byLabel.has(label)).map((label) => byLabel.get(label)),
    unlisted: labels.filter((label) => !byLabel.has(label)),
    other: chart.filter((row) => !requested.has(row.label)),
  };
}
