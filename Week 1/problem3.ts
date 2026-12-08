// type CampaignRow = {
//   name: string;
//   spend: number;
//   conversions: number | null;
// };

// function formatCpa(c: CampaignRow): string {
//   const convs = c.conversions ?? 0; // Treats null as 0!
//   if (convs === 0) {
//     return `${c.name}: 0 conversions -> Infinite CPA`;
//   }
//   return `${c.name}: CPA = $${(c.spend / convs).toFixed(2)}`;
// }

// Now say if a campaign do not have a conversion our code will assume it as 0
// The conversion did not arrived it is been loading.. our code will assume it as 0 too
// Someone forget to populate data or an API call failed it will presume it as 0 too


type NotTracked = {
  kind: "not_tracked";
};

type Pending = {
  kind: "pending";
  asOf: string; // e.g. "2026-12-03"
};

type Tracked = {
  kind: "tracked";
  n: number;
};

type ConversionStatus = NotTracked | Pending | Tracked;

type CampaignRow = {
  name: string;
  spend: number;
  conversions: ConversionStatus;
};

function assertNever(x: never): never {
  throw new Error(`Unhandled conversion status: ${JSON.stringify(x)}`);
}

function formatCpa(c: CampaignRow): string {
  switch (c.conversions.kind) {
    case "not_tracked":
      return `${c.name}: N/A (not tracked)`;
    case "pending":
      return `${c.name}: Pending (as of ${c.conversions.asOf})`;
    case "tracked":
      if (c.conversions.n === 0) {
        return `${c.name}: $0 conversions (0 sales)`;
      }
      return `${c.name}: CPA = $${(c.spend / c.conversions.n).toFixed(2)}`;
    default:
      return assertNever(c.conversions);
  }
}