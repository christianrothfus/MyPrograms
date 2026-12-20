import gameClasses.board;
import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.depthNode;
import searchNodes.pruningNode;
import searchNodes.randomNode;
import testingFiles.heuristicTester;

public class testSpace {
    private final int ADJACENT_INCREMENT_REWARD = 10;
    private final int ADJACENT_MERGABLE_REWARD = 4;
    private final int CORNER_TILE_REWARD = 10;
    private final int EMPTY_TILE_REWARD = 5;
    private final int GAME_OVER_PENALTY = -999;
    private final int MAX_TILE_SCALAR = 10;
    private final int[] params = new int[] {EMPTY_TILE_REWARD, ADJACENT_MERGABLE_REWARD, ADJACENT_INCREMENT_REWARD, CORNER_TILE_REWARD, MAX_TILE_SCALAR, GAME_OVER_PENALTY};

    public void main() {
        customHeuristic heuristic = new customHeuristic(params);
        // randomNode randomNode = new randomNode();
        depthNode depthNode = new depthNode(0, 3, heuristic);
        // pruningNode pruningNode = new pruningNode(0, 2, heuristic);
        
        // heuristicTester randomTester = new heuristicTester(heuristic, randomNode);
        heuristicTester depthTester = new heuristicTester(heuristic, depthNode);
        // heuristicTester pruningTester = new heuristicTester(heuristic, pruningNode);

        int[] empty = new int[] {0, 2, 5, 10};
        int[] mergable = new int[] {0, 2, 5, 10};
        int[] increment = new int[] {0, 2, 5, 10};
        int[] corner = new int[] {0};
        int[] maxTile = new int[] {0, 5};
        int[] gameOver = new int[] {-1000};

        testParameters(new int[][] {empty, mergable, increment, corner, maxTile, gameOver});

        // randomTester.fullGameTest(100);
        
        // pruningTester.fullGameTest(10);
        // depthTester.fullGameTest(100);
    }

    public static void testParameters(int[][] parameters) {
        
        if (parameters.length < 6) {throw new Error("Insufficient testing parameters provided");}

        int[] emptyTileRewards = parameters[0];
        int[] mergableRewards = parameters[1];
        int[] incrementRewards = parameters[2];
        
        int[] cornerRewards = parameters[3];
        int[] maxTileScalars = parameters[4];
        int[] gameOverPenalties = parameters[5];

        int totalTrials = 1;
        int trialsCompleted = 0;
        for (int[] parameterList : parameters) {totalTrials *= parameterList.length;}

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

    public static void testSlides(board boardTesting) {
        System.out.println("Up: " + boardTesting.slideUpIsValid());
        System.out.println("Down: " + boardTesting.slideDownIsValid());
        System.out.println("Left: " + boardTesting.slideLeftIsValid());
        System.out.println("Right: " + boardTesting.slideRightIsValid() + "\n");
    }

    public static void printBoard(board boardPassing) {System.out.println(boardPassing);}
}
