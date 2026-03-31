async function main() {
  // Get the signer for the specified wallet.
  const signer = await ethers.getSigner("0xa0BAb0D74545A3D1379eE5ad3c6DCD537B12D379");
  
  const Token = await ethers.getContractFactory("Token", signer);
  const token = Token.attach("0x8D492Cd5e7FF0F7Fe9C483de5fC3ef020D4B7415");

  const amount = ethers.parseUnits("1", 18);
  
  const tx = await token.roulette(1, amount);
  
  const receipt = await tx.wait();
  const events = await token.queryFilter(
    token.filters.Gamble(),
    receipt.blockNumber,
    receipt.blockNumber
  );
  const gambleEvent = events[events.length - 1];
  if (gambleEvent) {
    console.log("Player:", gambleEvent.args.from);
    console.log("Amount:", ethers.formatUnits(gambleEvent.args.value, 18), "BZT");
    console.log("Won:", gambleEvent.args.win);
    console.log("Winning number:", gambleEvent.args.winning_number);
    console.log("New balance:", ethers.formatUnits(await token.balanceOf(gambleEvent.args.from), 18), "BZT");
  }
  
  console.log("Transaction hash:", tx.hash);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});