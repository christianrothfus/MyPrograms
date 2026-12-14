package heuristics.boardHeuristics;

import gameClasses.board;

// This heuristic determines if the game is over.
// If the game is over, return the reward. If the game is not over, return 0.

public class gameOverHeuristic extends abstractBoardHeuristic {
    
    public gameOverHeuristic(float reward) {this.reward=reward;}

    public float calculateValue(board stateEvaluating) {
        if (stateEvaluating.gameIsOver() == true) {
            return reward;
        }

        return 0;
    }
}
