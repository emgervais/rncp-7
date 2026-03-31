#include "gomoku.hpp"

inline void sort_moves(move_t (&moves)[300], short move_count, bool turn)
{
    std::sort(moves, moves + move_count, [turn](const move_t &a, const move_t &b) {
            // For BLACK: sort descending by eval, for WHITE: ascending
            return (turn == BLACK) ? (a.eval > b.eval) : (a.eval < b.eval);
        }
    );
}

int new_minimax(move_t &move, bool turn, int alpha, int beta, int depth, int &total_evaluated, short* moves, short move_count, uint32_t* TTable)
{
    if (depth == 1 || move.eval < -100'000 || move.eval > 100'000) // means that it is a winning move
        return (move.eval);

    move_t s_moves[300];
    short new_moves[351];
    memcpy(new_moves, moves, move_count * sizeof(short));
    generate_legal_moves(move.boards[turn], move.boards[!turn], move.captures[turn], new_moves, &move_count, move.y * 19 + move.x);
    // move_count = generate_all_legal_moves(move.boards[turn], move.boards[!turn], move.captures[turn], moves);
    int is_capture;
    for (short i = 0; i < move_count; ++i)
    {
        s_moves[i].x = new_moves[i] % 19;
        s_moves[i].y = new_moves[i] / 19;
        total_evaluated++;
        is_capture = -1;
        s_moves[i].eval = star_heuristic(move.boards, turn, move.captures, s_moves[i].y, s_moves[i].x, move.eval, s_moves[i].boards, s_moves[i].captures, is_capture);
        s_moves[i].hash = updateZobristHash(move.hash, s_moves[i].y, s_moves[i].x, turn, depth);
        if (is_capture != -1) {
            // std::cout << "Capture: " << is_capture << std::endl;
            new_moves[move_count++] = is_capture;
        }
        if (turn == BLACK) {
            if (s_moves[i].eval > 100'000) // mean that it found winning move
                return (s_moves[i].eval); }
        else {
            if (s_moves[i].eval < -100'000)
                return (s_moves[i].eval); }
    }
    sort_moves(s_moves, move_count, turn); // now i need to sort them. i will call star_heuristc on every move and sort, depending on which turn is now. if turn is 0 that means we sort from biggrst to smallest.

    int best_eval;
    if (turn == BLACK) // maximizing player
    {
        best_eval = -1'000'000;
        for (short i = 0; i < move_count; ++i) // for move in moves
        {
            if(check_double_three(move.boards[turn], move.boards[!turn], s_moves[i].y, s_moves[i].x) || isPositionVisited(TTable, s_moves[i].hash))
                continue;
            int eval = new_minimax(s_moves[i], !turn, alpha, beta, depth - 1, total_evaluated, new_moves, move_count, TTable);
            if (eval > best_eval)
            {
                alpha = std::max(alpha, eval);
                best_eval = eval;
                if (best_eval > 100'000)
                    break;
            }
            if (beta <= alpha)
                break;
        }
    }
    else
    {
        best_eval = 1'000'000;
        for (short i = 0; i < move_count; ++i)
        {
            if(check_double_three(move.boards[turn], move.boards[!turn], s_moves[i].y, s_moves[i].x) || isPositionVisited(TTable, s_moves[i].hash))
                continue;
            int eval = new_minimax(s_moves[i], !turn, alpha, beta, depth - 1, total_evaluated, new_moves, move_count, TTable);
            if (eval < best_eval)
            {
                beta = std::min(beta, eval);
                best_eval = eval;
                if (best_eval < -1'000'000)
                    break;
            }
            if (beta <= alpha)
                break;
        }
    }
    return (best_eval);
}

BotResult new_bot_play(uint32_t (&boards)[2][19], bool turn, uint8_t (&captures)[2], int depth)
{
    initializeZobristTable();
    uint32_t* TTable = new uint32_t[300'000'000];
    move_t s_moves[300];
    short moves[300];

    int current_board_eval = bitwise_heuristic(boards[0], boards[1], captures[0], captures[1]); // easier to get initial eval from it, and later to use star_heuristic. But we also can pass this value from gomoku class in python.
    short move_count = generate_all_legal_moves(boards[turn], boards[!turn], captures[turn], moves);
    int total_evaluated = 0;
    int placehoder = 0;
    for (short i = 0; i < move_count; ++i)
    {
        total_evaluated++;
        std::cout << moves[i] << std::endl;
        s_moves[i].x = moves[i] % 19;
        s_moves[i].y = moves[i] / 19;
        s_moves[i].eval = star_heuristic(boards, turn, captures, s_moves[i].y, s_moves[i].x, current_board_eval, s_moves[i].boards, s_moves[i].captures, placehoder);
        s_moves[i].hash = computeZobristHash(s_moves[i].boards[0], s_moves[i].boards[1], depth);
        if (turn == BLACK) {
            if (s_moves[i].eval > 100'000) {
                delete[] TTable;
                return {(s_moves[i].y * 19 + s_moves[i].x), s_moves[i].eval}; }}
        else {
            if (s_moves[i].eval < -100'000) {
                delete[] TTable;
                return {(s_moves[i].y * 19 + s_moves[i].x), s_moves[i].eval};
            }
        }
    }
    sort_moves(s_moves, move_count, turn);

    short best_move = s_moves[0].x + s_moves[0].y * 19;

    int best_eval;
    if (turn == BLACK) // maximizing player
    {
        best_eval = -1'000'000;
        for (short i = 0; i < move_count; ++i) // for move in moves
        {
            int eval = new_minimax(s_moves[i], !turn, -1'000'000, 1'000'000, depth, total_evaluated, moves, move_count, TTable);
            if (eval > best_eval)
            {
                best_move = s_moves[i].y * 19 + s_moves[i].x;
                best_eval = eval;
                if (best_eval > 100'000)
                    break;
            }
        }
    }
    else
    {
        best_eval = 1'000'000;
        for (short i = 0; i < move_count; ++i)
        {
            int eval = new_minimax(s_moves[i], !turn, -1'000'000, 1'000'000, depth, total_evaluated, moves, move_count, TTable);
            if (eval < best_eval)
            {
                best_move = s_moves[i].y * 19 + s_moves[i].x;
                best_eval = eval;
                if (best_eval < -100'000)
                    break;
            }
        }
    }
    delete[] TTable;
    std::cout << "Total evaluated: " << total_evaluated << std::endl;
    return {best_move, best_eval};
}
