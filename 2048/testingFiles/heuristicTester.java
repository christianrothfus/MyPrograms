package testingFiles;

import gameClasses.board;

import heuristics.abstractHeuristic;
import searchNodes.abstractNode;
import searchNodes.randomNode;

public class heuristicTester {

    abstractHeuristic connectedHeuristic;
    abstractNode connectedNode;

    public heuristicTester(abstractHeuristic heuristic, abstractNode node) {
        this.connectedHeuristic = heuristic;
        this.connectedNode = node;
    }

    public void fullGameTest(int trials) {
        int[] resultDistribution = new int[15];

        long startTime = System.nanoTime();
        int totalMoves = 0;
        int totalNodes = 0;

        System.out.println("\nTesting " + connectedNode + "\n");

        for (int trial=1; trial<=trials; trial++) {
            board gameBoard = new board();
            gameBoard.createFreshState();
            connectedNode.setState(gameBoard);

            int trialDivisor = trials / 10;

            long trialStart = System.nanoTime();
            int trialMoves = 0;
            int trialNodes = 0;

            while (gameBoard.gameIsOver() == false) {
                connectedNode.refreshValue();

                int nodesEvaluated = connectedNode.getChildCount();
                trialNodes += nodesEvaluated;

                if (nodesEvaluated == 0 && !(connectedNode instanceof randomNode)) {System.out.println(connectedNode.getState()); throw new Error("");}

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

            resultDistribution[gameBoard.getMaxTileValue() - 1]++;

            if (trialDivisor != 0 && trial % trialDivisor == 0) {System.out.println(trial + " trials completed (" + (int) Math.pow(2, gameBoard.getMaxTileValue()) + ", "+ String.format("%,d", trialMoves) + " moves, " + trialRunTimeSeconds + " seconds, " + String.format("%,d", trialNodes) + " nodes)");}
        }

        long endTime = System.nanoTime();
        long runTimeSeconds = (endTime - startTime) / 1_000_000_000;
        System.out.println();
        System.out.println("TESTING COMPLETE");

        System.out.println("\n=== Trial Results ===");
        System.out.println("Games: " + trials);
        System.out.println("Total Moves: " + String.format("%,d", totalMoves));
        if (!(connectedNode instanceof randomNode)) {System.out.println("Total Nodes: " + String.format("%,d", totalNodes));}
        System.out.println("Runtime: " + runTimeSeconds + " seconds");

        System.out.println("\nMax tiles achieved: ");

        for (int idx=0; idx<15; idx++) {
            int tileSize = (int) Math.pow(2, (idx + 1));
            int resultCount = resultDistribution[idx];

            if (resultCount == 0) {continue;}

            System.out.println(String.format("%6s", tileSize) + ": " + resultDistribution[idx]);
        }

        System.out.println("\n=== Node Information ===");
        System.out.println(connectedNode);

        if (!(connectedNode instanceof randomNode)) {
            System.out.println("\n=== Heuristic Information ===\n" + connectedHeuristic);
        }

    }
}
