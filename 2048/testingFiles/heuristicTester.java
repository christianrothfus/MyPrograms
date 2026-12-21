package testingFiles;

import gameClasses.board;

import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.abstractNode;
import searchNodes.randomNode;

public class heuristicTester {

    private abstractNode connectedNode = null;

    private int[] bestResults = new int[15];
    private int[] testResults = new int[15];
    private int goodRuns = 0;
    private int goodRunThreshold = 1024;

    private boolean breakEarly = true;
    private int goodRunsTarget = 0;

    private boolean printStatusUpdates = true;
    private boolean printResults = true;
    private boolean printDistribution = true;
    private boolean printNode = true;
    private boolean printHeuristic = true;

    public heuristicTester() {}
    public heuristicTester(abstractNode node) {this.connectedNode = node;}

    public void disableStatusUpdates() {this.printStatusUpdates = false;}
    public void disableResults() {this.printResults = false;}
    public void disableDistribution() {this.printDistribution = false;}
    public void disableNodeDetails() {this.printNode = false;}
    public void disableHeuristicDetails() {this.printHeuristic = false;}
    public void disableAllPrints() {
        disableStatusUpdates();
        disableResults();
        disableDistribution();
        disableNodeDetails();
        disableHeuristicDetails();
    }

    public void enableStatusUpdates() {this.printStatusUpdates = true;}
    public void enableResults() {this.printResults = true;}
    public void enableDistribution() {this.printDistribution = true;}
    public void enableNodeDetails() {this.printNode = true;}
    public void enableHeuristicDetails() {this.printHeuristic = true;}
    public void enableAllPrints() {
        enableStatusUpdates();
        enableResults();
        enableDistribution();
        enableNodeDetails();
        enableHeuristicDetails();
    }

    public int getGoodRunCount() {return this.goodRuns;}

    public abstractNode getNode() {return this.connectedNode;}
    public void connectNode(abstractNode newNode) {this.connectedNode = newNode;}

    public void setGoodRunThreshold(int newThreshold) {this.goodRunThreshold = newThreshold;}

    public void setGoodRunTarget(int newTarget) {this.goodRunsTarget = newTarget;}

    public void beginTrials() {
        this.testResults = new int[15];
        this.goodRuns = 0;

        if (printNode == true) {System.out.println("\nTesting " + connectedNode);}

    }

    public void finishTrials(int trials, int totalMoves, int totalNodes, long runTimeSeconds) {
        System.out.println("\nTEST FINISHED");

        if (printResults == true) {
            System.out.println("\n=== Trial Results ===");
            System.out.println("Games: " + trials);
            System.out.println("Total Moves: " + String.format("%,d", totalMoves));
            if (!(connectedNode instanceof randomNode)) {System.out.println("Total Nodes: " + String.format("%,d", totalNodes));}
            System.out.println("Runtime: " + runTimeSeconds + " seconds");
        }

        if (printDistribution == true) {printDistribution(testResults);}

        if (printNode == true) {
            System.out.println("\n=== Node Information ===");
            System.out.println(connectedNode);
        }

        if (printHeuristic == true && !(connectedNode instanceof randomNode)) {
            System.out.println("\n=== Heuristic Information ===\n" + connectedNode.getHeuristic());
        }

    }

    public void beginTest() {
        this.goodRunsTarget = 0;
    }

    public void finishTest() {
        enableAllPrints();
    }
    
    // Tests the connected heuristic and node to see how well it performs.
    public void fullGameTest(int trials) {
        if (connectedNode == null) {throw new Error("Cannot test without a connected node");}
        if (connectedNode.getHeuristic() == null) {throw new Error("Cannot test a node without a connected heuristic");}

        board gameBoard = new board();
        connectedNode.connectBoard(gameBoard);

        long startTime = System.nanoTime();
        int totalMoves = 0;
        int totalNodes = 0;

        beginTrials();

        for (int trial=1; trial<=trials; trial++) {

            int goodRunsNeeded = goodRunsTarget - goodRuns;
            int trialsRemaining = trials - trial + 1;

            if (goodRunsNeeded > trialsRemaining && breakEarly == true) {
                System.out.println("\nCannot clear target of " + goodRunsTarget + ", breaking early.");
                return;
            }

            gameBoard.createFreshState();

            long trialStart = System.nanoTime();
            int trialMoves = 0;
            int trialNodes = 0;

            while (gameBoard.gameIsOver() == false) {
                connectedNode.refreshValue();

                int nodesEvaluated = connectedNode.getChildCount();
                trialNodes += nodesEvaluated;

                if (nodesEvaluated == 0 && !(connectedNode instanceof randomNode)) {
                    System.out.println(connectedNode.getBoard());
                    throw new Error("No nodes evaluated");
                }

                String recommendation = connectedNode.getRecommendation();

                if (recommendation == null) {System.out.println(gameBoard); throw new Error ("Recommendation is null");}
                if (recommendation.equals("")) {System.out.println(gameBoard); throw new Error("Recommendation is none");}

                if (recommendation.equals("up")) {gameBoard.slideUp(true);}
                else if (recommendation.equals("down")) {gameBoard.slideDown(true);}
                else if (recommendation.equals("left")) {gameBoard.slideLeft(true);}
                else if (recommendation.equals("right")) {gameBoard.slideRight(true);}
                
                trialMoves++;
            }

            totalMoves += trialMoves;
            totalNodes += trialNodes;
            long trialEnd = System.nanoTime();
            long trialRunTimeSeconds = (trialEnd - trialStart) / (long) 1_000_000_000;

            int trialResult = gameBoard.getMaxTileValue();
            testResults[trialResult - 1]++;
            if (Math.pow(2, trialResult) >= goodRunThreshold) {goodRuns++;}

            int trialDivisor = trials / 10;
            if (printStatusUpdates == true && trialDivisor != 0 && trial % trialDivisor == 0) {
                int maxTile = (int) Math.pow(2, trialResult);
                String movesString = String.format("%,d", trialMoves);
                String nodesString = String.format("%,d", trialNodes);

                System.out.println();
                System.out.print(trial + " trials completed (");
                System.out.print(maxTile + ", ");
                System.out.print(movesString + " moves, ");
                System.out.print(trialRunTimeSeconds + " seconds, ");
                System.out.print(nodesString + " nodes)");}
        }

        long endTime = System.nanoTime();
        long runTimeSeconds = (endTime - startTime) / 1_000_000_000;

        finishTrials(trials, totalMoves, totalNodes, runTimeSeconds);
    }

    // Tests each combination of the given parameters and determines which is the best.
    public void testParameters(int[][] heuristicParameters) {
        
        if (heuristicParameters.length != 6) {throw new Error("Insufficient testing parameters provided");}
        if (connectedNode == null) {throw new Error("No node connected, cannot test parameters");}

        beginTest();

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

                                disableStatusUpdates();
                                disableNodeDetails();

                                setGoodRunTarget(bestResult);
                                fullGameTest(100);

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

        if (bestHeuristic != null) {
            System.out.println("BEST TEST COMBINATION:");
            System.out.println(bestHeuristic);
            printDistribution(bestResults);
        }

        finishTest();
    }

    // Tests the given node with each given depth up to the given max depth
    public void testNode(abstractNode nodeTesting, int maxDepth, int trialsPerDepth) {
        beginTest();

        customHeuristic heuristic = new customHeuristic(new int[] {0, 5, 2, 0, 0, -1000});
        nodeTesting.connectHeuristic(heuristic);
        
        connectNode(nodeTesting);

        for (int depth=1; depth<=maxDepth; depth++) {
            nodeTesting.setMaxDepth(depth);
            fullGameTest(trialsPerDepth);
        }

        finishTest();
    }

    public void printDistribution(int[] resultArray) {
        System.out.println("\nMax tiles achieved: ");

        for (int idx=0; idx<15; idx++) {
            int tileSize = (int) Math.pow(2, (idx + 1));
            int resultCount = resultArray[idx];

            if (resultCount == 0) {continue;}

            System.out.println(String.format("%6s", tileSize) + ": " + resultArray[idx]);
        }
    }
}
