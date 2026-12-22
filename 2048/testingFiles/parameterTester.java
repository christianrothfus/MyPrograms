package testingFiles;

import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.randomNode;
import searchNodes.samplingNode;

// This tester takes a list of inputs for each heuristic parameter.
// Each combination of inputs is tested and the best is printed.
// The inputs are tested against a sampling node with depth 2 by default, but can be changed.

public class parameterTester extends abstractTester {

    private int[] bestResults = new int[15];
    private int totalTrials = 1;
    private int trialsPerTest = 100;

    private final int[] emptyTileRewards;
    private final int[] mergableRewards;
    private final int[] incrementRewards;
    
    private final int[] cornerRewards;
    private final int[] maxTileScalars;
    private final int[] gameOverPenalties;

    public parameterTester(int[][] heuristicParameters) {
        this.connectedNode = new samplingNode(0, 2);

        emptyTileRewards = heuristicParameters[0];
        mergableRewards = heuristicParameters[1];
        incrementRewards = heuristicParameters[2];
        
        cornerRewards = heuristicParameters[3];
        maxTileScalars = heuristicParameters[4];
        gameOverPenalties = heuristicParameters[5];

        for (int[] parameterList : heuristicParameters) {totalTrials *= parameterList.length;}
    }    

    public void performTest() {
        
        System.out.println("BEGINNING PARAMETER TEST");

        int trialsCompleted = 0;

        int bestResult = 0;
        customHeuristic bestHeuristic = null;

        for (int emptyTileReward : emptyTileRewards) {
            for (int mergableReward : mergableRewards) {
                for (int incrementReward : incrementRewards) {
                    for (int cornerReward : cornerRewards) {
                        for (int maxTileScalar : maxTileScalars) {
                            for (int gameOverPenalty : gameOverPenalties) {

                                int[] heuristicParams = new int[] {emptyTileReward, mergableReward, incrementReward, cornerReward, maxTileScalar, gameOverPenalty};
                                customHeuristic currentHeuristic = new customHeuristic(heuristicParams);
                                connectedNode.connectHeuristic(currentHeuristic);

                                if (connectedNode instanceof randomNode || connectedNode.getMaxDepth() < 3) {disableStatusUpdates();}
                                disableNodeDetails();

                                setGoodRunTarget(bestResult);
                                fullGameTest(trialsPerTest);

                                if (goodRuns > bestResult) {
                                    bestResult = goodRuns;
                                    bestResults = testResults;
                                    bestHeuristic = currentHeuristic;
                                }

                                trialsCompleted++;
                                System.out.println(trialsCompleted + "/" + totalTrials + " trials completed");
                            }
                        }
                    }
                }
            }
        }

        if (bestHeuristic != null && totalTrials > 1) {
            System.out.println("BEST TEST COMBINATION:");
            System.out.println(bestHeuristic);
            printDistribution(bestResults);
        }

        System.out.println("CONCLUDING PARAMETER TEST");
    }

    public void updateTrials(int newTrials) {this.trialsPerTest = newTrials;}
}
