// SPDX-License-Identifier: UNLICENSED

pragma solidity ^0.8.0;

interface IERC20 {
    function totalSupply() external view returns (uint256);
    function balanceOf(address account) external view returns (uint256);

    // Transfers 'amount' tokens to address 'to' and returns whether the operation succeeded.
    // Emits a Transfer event.
    function transfer(address to, uint256 amount) external returns (bool);

    // Returns the amount which 'spender' is still allowed to withdraw from 'owner'.
    function allowance(address _owner, address spender) external view returns (uint256);

    // Allows 'spender' to withdraw from your account multiple times, up to the 'amount' value.
    // Emits an Approval event.
    function approve(address spender, uint256 amount) external returns (bool);

    // Transfer.
    // Emits a Transfer event.
    function transferFrom(address from, address to, uint256 amount) external returns (bool);

    // Roulette game
    // emit a Gamble event.
    // Returns whether the operation succeeded.
    function roulette(uint8 num, uint256 amount) external returns (bool);
    
    // Event: Transfer - emitted when tokens are transferred from one account to another.
    event Transfer(address indexed from, address indexed to, uint256 value);
    
    // Event: Gamble - emitted when a roulette game is played.
    event Gamble(address indexed from, uint256 value, bool win, uint8 winning_number);
    
    // Event: Approval - emitted when an account approves another to withdraw tokens from their account.
    event Approval(address indexed owner, address indexed spender, uint256 value);
}

contract Token is IERC20 {
    string public name = "Bozo42 Token";
    string public symbol = "BZT";
    uint8 public decimals = 18;
    
    // Total supply is set to 1,000,000 multiplied by 10^decimals to support fractional tokens.
    uint256 public override totalSupply = 1000000 * (10 ** uint256(decimals));

    // Address of the contract owner; has extra privileges.
    address public owner;
    
    // Mapping to keep track of account balances.
    mapping(address => uint256) private balances;
    
    // Nested mapping to keep track of allowances:
    // How much one address is allowed to spend from another's balance.
    mapping(address => mapping(address => uint256)) private allowances;

    // Modifier to restrict function calls to only the owner.
    modifier onlyOwner() {
        require(msg.sender == owner, "Caller is not the owner");
        _;
    }

    /*
     Constructor: Initializes the token.
     Sets the deployer's balance to the total supply and designates the deployer as the owner.
    */
    constructor() {
        balances[msg.sender] = totalSupply;
        owner = msg.sender;
    }

    /*
     Function: transferOwnership
     Allows the current owner to transfer ownership of the contract to a new owner.
     Requirements: newOwner should not be the zero address.
    */
    function transferOwnership(address newOwner) external onlyOwner {
        require(newOwner != address(0), "New owner is the zero address");
        owner = newOwner;
    }

    /*
     Function: balanceOf
     Returns the balance of tokens for the given address 'account'.
    */
    function balanceOf(address account) external view override returns (uint256) {
        return balances[account];
    }

    /*
     Function: transfer
     Transfers a specified amount of tokens from the sender's account to the account identified by 'to'.
     Requirements: The sender must have at least 'amount' tokens.
     Updates balances for sender and receiver and emits a Transfer event.
    */
    function transfer(address to, uint256 amount) external override returns (bool) {
        require(balances[msg.sender] >= amount, "Not enough tokens");
        balances[msg.sender] -= amount;
        balances[to] += amount;
        emit Transfer(msg.sender, to, amount);
        return true;
    }

    /*
     Function: allowance
     Returns the current amount that 'spender' is allowed to withdraw from '_owner''s account.
    */
    function allowance(address _owner, address spender) external view override returns (uint256) {
        return allowances[_owner][spender];
    }

    /*
     Function: approve
     Allows 'spender' to withdraw from the sender's account multiple times, up to the 'amount' specified.
     Sets the allowance and emits an Approval event.
    */
    function approve(address spender, uint256 amount) external override returns (bool) {
        allowances[msg.sender][spender] = amount;
        emit Approval(msg.sender, spender, amount);
        return true;
    }

    /*
     Function: transferFrom
     Moves 'amount' tokens from 'from' to 'to' using the token allowance mechanism.
     Requirements:
         - 'from' must have at least 'amount' tokens.
         - The caller must have an allowance of at least 'amount' tokens approved by 'from'.
     Updates balances, reduces the allowance, and emits a Transfer event.
    */
    function transferFrom(address from, address to, uint256 amount) external override returns (bool) {
        require(balances[from] >= amount, "Not enough tokens");
        require(allowances[from][msg.sender] >= amount, "Allowance exceeded");
        balances[from] -= amount;
        balances[to] += amount;
        allowances[from][msg.sender] -= amount;
        emit Transfer(from, to, amount);
        return true;
    }

    /*
     Function: random
     Provides a pseudo-random number generation based on block timestamp and previous randomness value (block.prevrandao).
     Note: This should not be used for secure randomness in production contracts.
     Returns: A pseudo-random uint8 value between 0 and 1.
    */
    function random() private view returns (uint8) {
        return uint8(uint256(keccak256(abi.encodePacked(block.timestamp, block.prevrandao))) % 2);
    }

    // Variable to store mock randomness for testing purposes.
    // If mockRandom has a value less than 3, it will be used instead of generating randomness.
    uint8 private mockRandom = 3;

    /*
     Function: setRandomMock
     Allows the owner to set a mock random value for testing the roulette game.
     Parameter: _mockRandom - value used to override randomness. A value < 3 forces a deterministic outcome.
    */
    function setRandomMock(uint8 _mockRandom) external onlyOwner {
        mockRandom = _mockRandom;
    }

    /*
     Function: roulette
     Implements a roulette game where the user bets an 'amount' of tokens on a number (0 or 1).
     Process:
         1. Validate that the guessed number (num) is valid (0 or 1).
         2. Ensure the sender has enough tokens to place the bet.
         3. Transfer the bet amount from the gambler to the owner.
         4. Determine the winning number using either the mock random (if set) or the random function.
         5. If the player wins (guessed number matches random outcome):
             - Check that the owner has enough tokens to pay the winnings (2x the bet).
             - Transfer the winnings (2x bet) from the owner back to the player.
         6. Emit a Gamble event containing the details of the play.
         7. Return true upon successful execution.
    */
    function roulette(uint8 num, uint256 amount) external override returns (bool) {
        // Validate that the roulette number is either 0 or 1.
        require(num <= 1, "Invalid number");
        // Ensure the player has enough tokens to place their bet.
        require(balances[msg.sender] >= amount, "Not enough tokens");

        bool win = false;
        // The bet amount is transferred to the owner as the stake.
        balances[owner] += amount;
        balances[msg.sender] -= amount;

        // Use mockRandom if it is set (value less than 3), otherwise call random() for pseudo-random outcome.
        uint8 rand = mockRandom < 3 ? mockRandom : random();
        // Reset mockRandom back to default after usage.
        mockRandom = 3;

        // If the player's guess matches the randomly determined number:
        if (rand == num) {
            // Check if owner has enough tokens to pay back twice the bet.
            require(balances[owner] >= amount * 2, "Owner does not have enough tokens for payout");
            // Payout: transfer winnings from owner to the gambler.
            balances[msg.sender] += amount * 2;
            balances[owner] -= amount * 2;
            win = true;
        }

        // Emit the Gamble event with details: address of gambler, bet amount, win status, and winning number.
        emit Gamble(msg.sender, amount, win, rand);
        return true;
    }
}