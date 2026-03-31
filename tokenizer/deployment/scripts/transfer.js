async function main() {
  // Get the contract to interact with
  const Token = await ethers.getContractFactory("Token");
  const token = Token.attach("0x8D492Cd5e7FF0F7Fe9C483de5fC3ef020D4B7415");

  // Define the recipient and amount
  const recipient = "0xa0BAb0D74545A3D1379eE5ad3c6DCD537B12D379";
  const amount = ethers.parseUnits("100", 18);

  // Make the transaction
  const tx = await token.transfer(recipient, amount);
  console.log("Transaction hash:", tx.hash);

  await tx.wait();
  console.log("Transaction confirmed");
}

main()
  .then(() => process.exit(0))
  .catch((error) => {
    console.error(error);
    process.exit(1);
  });