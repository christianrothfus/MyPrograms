package heuristics.tileHeuristics;

import gameClasses.board;
import gameClasses.tile;

// This heuristic rewards tiles being adjacent to tiles that are close in size.
// Returns the reward if the tile has an adjacent tile with smaller value, otherwise 0.

public class tileStepHeuristic extends abstractTileHeuristic {
    private int stepSizeCutoff = 1; // The maximum difference between the tiles to return the reward
    private int minimumSizeCutoff = 5; // The minimum tile value for the smaller tile to return the reward.

    public tileStepHeuristic(float reward) {this.reward=reward;}

    public float calculateValue(tile tileEvaluating) {
        int valueChecking = tileEvaluating.getValue();
        int tileRow = tileEvaluating.getRow();
        int tileCol = tileEvaluating.getCol();

        if (valueChecking < minimumSizeCutoff + stepSizeCutoff) {return 0;}

        board parentState = tileEvaluating.getParentBoard();

        for (int[] positionAdjustment : new int[][] {{-1, 0}, {1, 0}, {0, -1}, {0, 1}}) {
            for (int adjustmentMultiplier=1; adjustmentMultiplier<=3; adjustmentMultiplier++) {
                int adjustedRow = tileRow + positionAdjustment[0] * adjustmentMultiplier;
                int adjustedCol = tileCol + positionAdjustment[1] * adjustmentMultiplier;

                if (adjustedRow < 1 || adjustedRow > 4 || adjustedCol < 1 || adjustedCol > 4) {break;}

                tile checkingAgainst = parentState.getTile(adjustedRow, adjustedCol);
                int valueCheckingAgainst = checkingAgainst.getValue();

                if (valueChecking - valueCheckingAgainst <= minimumSizeCutoff) {return reward;}
                if (valueCheckingAgainst == 0) {continue;}
                if (valueCheckingAgainst < minimumSizeCutoff || valueChecking <= valueCheckingAgainst) {break;} 
            }
        }

        return 0;
    }

    public void setStepSizeCutoff(int newStepSizeCutoff) {this.stepSizeCutoff = newStepSizeCutoff;}
    public void setMinimumSizeCuttof(int newMinimumSizeCutoff) {this.minimumSizeCutoff = newMinimumSizeCutoff;}
}
