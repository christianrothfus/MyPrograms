import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.*;
import testingFiles.heuristicTester;

public class testSpace {
    public void main() {
        boolean testingParameters = false;
        boolean testingNode = true;

        if (testingParameters == true) {
            int[] empty = new int[] {0, 1, 2, 5, 10};
            int[] mergable = new int[] {0, 1, 2, 5, 10};
            int[] increment = new int[] {0, 1, 2, 5, 10};
            int[] corner = new int[] {0};
            int[] maxTile = new int[] {0};
            int[] gameOver = new int[] {-1000};

            testParameters(new int[][] {empty, mergable, increment, corner, maxTile, gameOver});
        }

        if (testingNode == true) {
            samplingNode samplingNode = new samplingNode(0, 3, null);
            testNode(samplingNode, 100);
        }
    }

    public static void testParameters(int[][] heuristicParameters) {
        
        if (heuristicParameters.length != 6) {throw new Error("Insufficient testing parameters provided");}

        int[] emptyTileRewards = heuristicParameters[0];
        int[] mergableRewards = heuristicParameters[1];
        int[] incrementRewards = heuristicParameters[2];
        
        int[] cornerRewards = heuristicParameters[3];
        int[] maxTileScalars = heuristicParameters[4];
        int[] gameOverPenalties = heuristicParameters[5];

        int totalTrials = 1;
        int trialsCompleted = 0;
        for (int[] parameterList : heuristicParameters) {totalTrials *= parameterList.length;}

        int bestResult = 0;
        heuristicTester bestTest = null;

        for (int emptyTileReward : emptyTileRewards) {
            for (int mergableReward : mergableRewards) {
                for (int incrementReward : incrementRewards) {
                    for (int cornerReward : cornerRewards) {
                        for (int maxTileScalar : maxTileScalars) {
                            for (int gameOverPenalty : gameOverPenalties) {
                                int[] heuristicParams = new int[] {emptyTileReward, mergableReward, incrementReward, cornerReward, maxTileScalar, gameOverPenalty};

                                customHeuristic currentHeuristic = new customHeuristic(heuristicParams);
                                depthNode currentNode =  new depthNode(0, 2, currentHeuristic);
                                heuristicTester currentTester = new heuristicTester(currentHeuristic, currentNode);

                                currentTester.disableStatusUpdates();
                                currentTester.disableNodeDetails();

                                currentTester.setGoodRunTarget(bestResult);
                                currentTester.fullGameTest(100);

                                int goodRuns = currentTester.getGoodRunCount();
                                if (goodRuns > bestResult) {bestResult = goodRuns; bestTest = currentTester;}

                                trialsCompleted++;
                                System.out.println(trialsCompleted + "/" + totalTrials + " trials completed");
                            }
                        }
                    }
                }
            }
        }

        if (bestTest != null) {
            System.out.println("BEST TEST COMBINATION:");
            System.out.println(bestTest.getHeuristic());
            bestTest.printDistribution();
        }
    }

    public static void testNode(abstractNode nodeTesting, int trialsPerDepth) {
        customHeuristic heuristic = new customHeuristic(new int[] {0, 5, 2, 0, 0, -1000});
        nodeTesting.connectHeuristic(heuristic);

        for (int depth=1; depth<=3; depth++) {
            nodeTesting.setMaxDepth(depth);

            heuristicTester tester = new heuristicTester(heuristic, nodeTesting);
            tester.fullGameTest(trialsPerDepth);
        }
    }
}
