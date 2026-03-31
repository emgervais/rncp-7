git clone url
cd url/deployment
npm install
npx hardhat vars set INFURA_API_KEY
npx hardhat vars set PRIVATE_KEY
npx hardhat vars set ETHERSCAN_API_KEY
npx hardhat vars set TEST_PRIVATE_KEY

npx hardhat compile

npx hardhat test
npx hardhat ignition deploy ignition/modules/Token.js --network sepolia
npx hardhat verify CONTRACT_ADDRESS --network sepolia