type PaymentMethod = {
  kind: "cash" | "card" | "wallet"| "bank";
  number?: string;
  expiry?: string;
  provider?: string;
};

function describePayment(pm: PaymentMethod): string {
  switch (pm.kind) {
    case "cash":
      return "Cash";
    case "card":
      return `Card ending ${pm.number?.slice(-4)} (exp ${pm.expiry})`;
    default:
      return `Wallet: ${pm.provider}`;
  }
}


console.log(describePayment({ kind: "cash", number: "4111111111111234" }));
console.log(describePayment({ kind: "card" }));
console.log(describePayment({kind: "bank"}))

// type Cash = {
//   kind: "cash";
// };

// type Card = {
//   kind: "card";
//   number: string;
//   expiry: string;
// };

// type Wallet = {
//   kind: "wallet";
//   provider: string;
// };

// type Bank = {
//     kind: "bank"
//     ifsc: string
// }

// type PaymentMethod = Cash | Card | Wallet | Bank;

// function assertNever(x: never): never {
//   throw new Error(`Unhandled variant: ${JSON.stringify(x)}`);
// }

// function describePayment(pm: PaymentMethod): string {
//   switch (pm.kind) {
//     case "cash":
//       return "Cash";
//     case "card":
//       return `Card ending ${pm.number.slice(-4)} (exp ${pm.expiry})`;
//     case "wallet":
//       return `Wallet: ${pm.provider}`;
//     default:
//       return assertNever(pm);
//   }
// }

// //Here we used the discriminated unions and Exhaustive Checking so if i try to describe payment
// //with cash and added it will stop me to add card details or if any developer try to add another method 
// //and forgot to add to describe payment the code wont run
// console.log(describePayment({ kind: "cash" , }));
// console.log(describePayment({ kind: "card", number: "4111111111111234", expiry: "12/28" }));
// console.log(describePayment({ kind: "wallet", provider: "Apple Pay" }));

