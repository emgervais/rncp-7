const { expect } = require("chai");

// We use `loadFixture` to share common setups (or fixtures) between tests.
// Using this simplifies your tests and makes them run faster, by taking
// advantage of Hardhat Network's snapshot functionality.
const { loadFixture } = require("@nomicfoundation/hardhat-toolbox/network-helpers");

// `describe` is a Mocha function that allows you to organize your tests.
// Having your tests organized makes debugging them easier. All Mocha
// functions are available in the global scope.
//
// `describe` receives the name of a section of your test suite, and a
// callback. The callback must define the tests of that section. This callback
// can't be an async function.
describe("Token contract", function () {
  async function deployTokenFixture() {
    //get the contract
    const Token = await ethers.getContractFactory("Token");
    //get the test accounts
    const [owner, addr1, addr2] = await ethers.getSigners();
    //deploy the token
    const hardhatToken = await Token.deploy();

    return { hardhatToken, owner, addr1, addr2 };
  }

  describe("Deployment", function () {

    it("Should assign the total supply of tokens to the owner", async function () {
      const { hardhatToken, owner } = await loadFixture(deployTokenFixture);
      const ownerBalance = await hardhatToken.balanceOf(owner.address);
      expect(await hardhatToken.totalSupply()).to.equal(ownerBalance);
    });
  });

  describe("Transactions", function () {
    it("Should transfer tokens between accounts", async function () {
      //load fixture save a certain state of the contract, the accounts and the blockchain to allow for testing to be consistent
      const { hardhatToken, owner, addr1, addr2 } = await loadFixture(deployTokenFixture);

      await expect(hardhatToken.transfer(addr1.address, 50))//expect (what we expect to happen) .to.emit (what we expect to emit) .withArgs (what we expect to be the arguments)
        .to.emit(hardhatToken, "Transfer")
        .withArgs(owner.address, addr1.address, 50);

      //check if the balance is correct
      const addr1Balance = await hardhatToken.balanceOf(addr1.address);
      expect(addr1Balance).to.equal(50);

      //transfer from addr1 to addr2 need to connect before to be the sender
      await expect(hardhatToken.connect(addr1).transfer(addr2.address, 50))
        .to.emit(hardhatToken, "Transfer")
        .withArgs(addr1.address, addr2.address, 50);

      const addr2Balance = await hardhatToken.balanceOf(addr2.address);
      expect(addr2Balance).to.equal(50);
    });

    it("Should fail if sender doesn't have enough tokens", async function () {
      const { hardhatToken, owner, addr1 } = await loadFixture(deployTokenFixture);
      const initialOwnerBalance = await hardhatToken.balanceOf(owner.address);
      //no transfer from owner to addr1 this time so fail because 0 token in addr1. reverted is from the require() in the contract
      await expect(
        hardhatToken.connect(addr1).transfer(owner.address, 1)
      ).to.be.revertedWith("Not enough tokens");

      expect(await hardhatToken.balanceOf(owner.address)).to.equal(initialOwnerBalance);
    });

    it("Should update allowances correctly", async function () {
      const { hardhatToken, owner, addr1 } = await loadFixture(deployTokenFixture);
      
      await expect(hardhatToken.approve(addr1.address, 100))
        .to.emit(hardhatToken, "Approval")
        .withArgs(owner.address, addr1.address, 100);

      expect(await hardhatToken.allowance(owner.address, addr1.address)).to.equal(100);
    });

    it("Should transfer tokens using transferFrom", async function () {
      const { hardhatToken, owner, addr1, addr2 } = await loadFixture(deployTokenFixture);

      await hardhatToken.approve(addr1.address, 100);

      await expect(hardhatToken.connect(addr1).transferFrom(owner.address, addr2.address, 100))
        .to.emit(hardhatToken, "Transfer")
        .withArgs(owner.address, addr2.address, 100);

      expect(await hardhatToken.balanceOf(addr2.address)).to.equal(100);
      expect(await hardhatToken.allowance(owner.address, addr1.address)).to.equal(0);
    });

    it("Should fail transferFrom if allowance is not enough", async function () {
      const { hardhatToken, owner, addr1, addr2 } = await loadFixture(deployTokenFixture);

      await expect(
        hardhatToken.connect(addr1).transferFrom(owner.address, addr2.address, 100)
      ).to.be.revertedWith("Allowance exceeded");
    });
  });
  describe("roulette", function () {
    it ("Should fail for lack of funds", async function () {
      const { hardhatToken, owner, addr1 } = await loadFixture(deployTokenFixture);

      await expect(hardhatToken.connect(addr1).roulette(1, 10))
      .to.be.revertedWith("Not enough tokens");
    });
     it("Should allow a user to win against the house", async function () {
       const { hardhatToken, owner, addr1 } = await loadFixture(deployTokenFixture);

       await hardhatToken.approve(addr1.address, 110);

       await expect(hardhatToken.connect(addr1).transferFrom(owner.address, addr1.address, 10))
           .to.emit(hardhatToken, "Transfer")
           .withArgs(owner.address, addr1.address, 10);

       await hardhatToken.setRandomMock(1);

       await expect(hardhatToken.connect(addr1).roulette(1, 10))
           .to.emit(hardhatToken, "Gamble")
           .withArgs(addr1.address, 10, true, 1);

       const ownerBalance = await hardhatToken.balanceOf(owner.address);
       const addr1Balance = await hardhatToken.balanceOf(addr1.address);
       expect(ownerBalance).to.equal(BigInt(await hardhatToken.totalSupply()) - BigInt(10 * 2));
       expect(addr1Balance).to.equal(BigInt(10 * 2));
   });

    it("Should allow a user to lose against the house", async function () {
      const { hardhatToken, owner, addr1 } = await loadFixture(deployTokenFixture);
  
      await hardhatToken.approve(addr1.address, 110);
  
      await expect(hardhatToken.connect(addr1).transferFrom(owner.address, addr1.address, 10))
          .to.emit(hardhatToken, "Transfer")
          .withArgs(owner.address, addr1.address, 10);
  
      await hardhatToken.setRandomMock(0);
  
      await expect(hardhatToken.connect(addr1).roulette(1, 10))
          .to.emit(hardhatToken, "Gamble")
          .withArgs(addr1.address, 10, false, 0);
  
      const ownerBalance = await hardhatToken.balanceOf(owner.address);
      const addr1Balance = await hardhatToken.balanceOf(addr1.address);
      expect(ownerBalance).to.equal(BigInt(await hardhatToken.totalSupply()));
      expect(addr1Balance).to.equal(BigInt(0));
    });
  });
});