For the Tokenizer project i had to create a new token and deploy it on the blockchain. The name Bozo42 Token was chosen due to a long running joke in my 42 studies. I first try to use truffle to implement the token but quickly realise that the library is not being updated anymore and therefore cause a lot of dependencies issues. I switched to hardhat after that because of their extensive documentation and tutorial on how to use their tool and web3 in general. the contract is coded in solidity as this is the standard language for web3 and everything related to the testing and deployment is in js for hardhat. To deploy my token on the ETH blockchain i use ignition and deplot it on the sepolia testnet. Lastly i had to verify the contracts to have it visible on etherscan.

My token is deployed on the ETH Blockchain respect the ERC-20 standards and have the required functions implemented in the contract:
-   totalSupply()
-   balanceOf()
-   transfer()
-   allowance()
-   approve()
-   transferFrom()

Events
-   Transfer
-   Approve

It also includes one key feature. A roulette function which allow the user to gamble their token against the house. choose a number between 0 and 10 inclusively and the amount to bet. If winning x10 the bet amount.
Good luck!

contract address = 0x8D492Cd5e7FF0F7Fe9C483de5fC3ef020D4B7415