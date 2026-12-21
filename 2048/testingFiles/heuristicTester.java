package testingFiles;

import gameClasses.board;

import heuristics.abstractHeuristic;
import searchNodes.abstractNode;
import searchNodes.randomNode;

public class heuristicTester {

    private abstractHeuristic connectedHeuristic;
    private abstractNode connectedNode;

    private int[] results = new int[15];
    private int goodRuns = 0;
    private int goodRunThreshold = 1024;

    private boolean breakEarly = true;
    private int goodRunsTarget = 0;

    private boolean printStatusUpdates = true;
    private boolean printResults = true;
    private boolean printDistribution = true;
    private boolean printNode = true;
    private boolean printHeuristic = true;

    public heuristicTester(abstractHeuristic heuristic, abstractNode node) {
        this.connectedHeuristic = heuristic;
        this.connectedNode = node;
    }

    public void disableStatusUpdates() {this.printStatusUpdates = false;}
    public void disableResults() {this.printResults = false;}
    public void disableDistribution() {this.printDistribution = false;}
    public void disableNodeDetails() {this.printNode = false;}
    public void disableHeuristicDetails() {this.printHeuristic = false;}

    public void enableStatusUpdates() {this.printStatusUpdates = true;}
    public void enableResults() {this.printResults = true;}
    public void enableDistribution() {this.printDistribution = true;}
    public void enableNodeDetails() {this.printNode = true;}
    public void enableHeuristicDetails() {this.printHeuristic = true;}

    public int getGoodRunCount() {return this.goodRuns;}
    public abstractHeuristic getHeuristic() {return this.connectedHeuristic;}
    public abstractNode getNode() {return this.connectedNode;}

    public void setGoodRunThreshold(int newThreshold) {this.goodRunThreshold = newThreshold;}

    public void setGoodRunTarget(int newTarget) {this.goodRunsTarget = newTarget;}
    
    // This function tests the connected heuristic and node to see how well it performs.
    public void fullGameTest(int trials) {
        long startTime = System.nanoTime();
        int totalMoves = 0;
        int totalNodes = 0;

        if (printNode == true) {System.out.println("\nTesting " + connectedNode + "\n");}

        for (int trial=1; trial<=trials; trial++) {

            int goodRunsNeeded = goodRunsTarget - goodRuns;
            int trialsRemaining = trials - trial + 1;

            if (goodRunsNeeded > trialsRemaining && breakEarly == true) {
                System.out.println();
                System.out.println("Cannot clear target of " + goodRunsTarget + ", breaking early.");
                return;
            }

            board gameBoard = new board();
            gameBoard.createFreshState();
            connectedNode.connectBoard(gameBoard);

            int trialDivisor = trials / 10;

            long trialStart = System.nanoTime();
            int trialMoves = 0;
            int trialNodes = 0;

            while (gameBoard.gameIsOver() == false) {
                connectedNode.refreshValue();

                int nodesEvaluated = connectedNode.getChildCount();
                trialNodes += nodesEvaluated;

                if (nodesEvaluated == 0 && !(connectedNode instanceof randomNode)) {System.out.println(connectedNode.getBoard()); throw new Error("");}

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
            results[trialResult - 1]++;
            if (Math.pow(2, trialResult) >= goodRunThreshold) {goodRuns++;}

            if (printStatusUpdates == true && trialDivisor != 0 && trial % trialDivisor == 0) {
                int maxTile = (int) Math.pow(2, gameBoard.getMaxTileValue());
                String movesString = String.format("%,d", trialMoves);
                String nodesString = String.format("%,d", trialNodes);

                System.out.println();
                System.out.print(trial + " trials completed (");
                System.out.print(maxTile + ", ");
                System.out.print(movesString + " moves, ");
                System.out.print(trialRunTimeSeconds + " seconds, ");
                System.out.print(nodesString + " nodes)");}
        }

        System.out.println();
        long endTime = System.nanoTime();
        long runTimeSeconds = (endTime - startTime) / 1_000_000_000;
        System.out.println();
        System.out.println("TESTING COMPLETE");

        if (printResults == true) {
            System.out.println("\n=== Trial Results ===");
            System.out.println("Games: " + trials);
            System.out.println("Total Moves: " + String.format("%,d", totalMoves));
            if (!(connectedNode instanceof randomNode)) {System.out.println("Total Nodes: " + String.format("%,d", totalNodes));}
            System.out.println("Runtime: " + runTimeSeconds + " seconds");
        }

        if (printDistribution == true) {printDistribution();}

        if (printNode == true) {
            System.out.println("\n=== Node Information ===");
            System.out.println(connectedNode);
        }

        if (printHeuristic == true && !(connectedNode instanceof randomNode)) {
            System.out.println("\n=== Heuristic Information ===\n" + connectedHeuristic);
        }
    }

    public void printDistribution() {
        System.out.println("\nMax tiles achieved: ");

        for (int idx=0; idx<15; idx++) {
            int tileSize = (int) Math.pow(2, (idx + 1));
            int resultCount = results[idx];

            if (resultCount == 0) {continue;}

            System.out.println(String.format("%6s", tileSize) + ": " + results[idx]);
        }
    }
}
