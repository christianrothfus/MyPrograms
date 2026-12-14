package heuristics.boardHeuristics;

import gameClasses.board;

// This heuristic rewards the board for having a higher max tile.
// The function returns a value based on the reward type and reward amount.
// If something goes wrong and the reward type is equivalent to a scalar with reward value of 1.

public class maxTileHeuristic extends abstractBoardHeuristic {
    private String rewardType = "scalar";

    public maxTileHeuristic(float reward) {this.reward = reward;}

    public float calculateValue(board stateEvaluating) {
        int maxTileValue = stateEvaluating.getMaxTileValue();

        switch (rewardType) {
            case "scalar":
                return maxTileValue * reward;
            case "exponential":
                return (float) Math.pow(reward, maxTileValue);
            default:
                return maxTileValue;
        }
    }

    public void setRewardType(String newRewardType) {this.rewardType = newRewardType;}
}
