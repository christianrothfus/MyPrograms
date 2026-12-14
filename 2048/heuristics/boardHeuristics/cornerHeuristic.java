package heuristics.boardHeuristics;

import gameClasses.board;

// This heuristic checks to see if the board's highest value tile is in one of the four corners.
// If yes, it returns the reward. If no, it returns 0.

public class cornerHeuristic extends abstractBoardHeuristic {

    public cornerHeuristic(float reward) {this.reward = reward;}

    public float calculateValue(board stateEvaluating) {
        int maxTileValue = stateEvaluating.getMaxTileValue();

        if (stateEvaluating.getTile(1, 1).getValue() == maxTileValue) {return reward;}
        else if (stateEvaluating.getTile(1, 4).getValue() == maxTileValue) {return reward;}
        else if (stateEvaluating.getTile(4, 1).getValue() == maxTileValue) {return reward;}
        else if (stateEvaluating.getTile(4, 4).getValue() == maxTileValue) {return reward;}
        else {return 0;}
    }
}
