type Draft={
    kind: "draft"
}
type Published={
    kind: "published"
    publish_id: string
}
type Paused={
    kind: "paused"
    publish_id: string
}

type Campaign = Draft | Published | Paused

function assertNever(x:never): never{
    throw new Error(`Unhandled campaign state: ${JSON.stringify(x)}`)
}

function getStatusLabel(c: Campaign): string{
    switch (c.kind) {
    case "draft":
      return "Draft (no platform ID)";
    case "published":
      return `Published (${c.publish_id})`;
    case "paused":
      return `Paused (${c.publish_id})`;
    default:
      return assertNever(c);
  }

}
console.log(getStatusLabel({ kind: "draft" }));
console.log(getStatusLabel({ kind: "published", publish_id: "cmp_101" }));
console.log(getStatusLabel({ kind: "paused", publish_id: "cmp_101" }));