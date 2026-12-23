package heuristics.tileHeuristics;

import gameClasses.board;
import gameClasses.tile;

// This heuristic checks a tile to see if it is adjacent to a tile of the same value.
// If it is adjacent to a tile of the same value it returns the reward, otherwise it returns 0.

public class tileMergableHeuristic extends abstractTileHeuristic{

    public tileMergableHeuristic(float reward) {this.reward=reward;}

    public float calculateValue(tile tileEvaluating) {
        int valueChecking = tileEvaluating.getValue();
        int tileRow = tileEvaluating.getRow();
        int tileCol = tileEvaluating.getCol();

        board parentState = tileEvaluating.getParentBoard();

        if (valueChecking == 0) {return 0;}

        for (int[] positionAdjustment : new int[][] {{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
            for (int adjustmentMultiplier=1; adjustmentMultiplier<=3; adjustmentMultiplier++) {
                int adjustedRow = tileRow + positionAdjustment[0] * adjustmentMultiplier;
                int adjustedCol = tileCol + positionAdjustment[1] * adjustmentMultiplier;

                if (adjustedRow < 1 || adjustedRow > 4 || adjustedCol < 1 || adjustedCol > 4) {break;}

                tile checkingAgainst = parentState.getTile(adjustedRow, adjustedCol);
                int valueCheckingAgainst = checkingAgainst.getValue();

                if (valueChecking == valueCheckingAgainst) {return reward;}
                else if (valueCheckingAgainst == 0) {continue;}
                else {break;}
            }
        }

        return 0;
    }
}
