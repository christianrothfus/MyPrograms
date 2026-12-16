package testingFiles;

import gameClasses.board;

import heuristics.abstractHeuristic;
import searchNodes.abstractNode;

public class heuristicTester {

    abstractHeuristic connectedHeuristic;
    abstractNode connectedNode;

    boolean printBoard = false;
    boolean includeTrialResult = true;

    public heuristicTester(abstractHeuristic heuristic, abstractNode node) {
        this.connectedHeuristic = heuristic;
        this.connectedNode = node;
    }

    public void testHeuristic(int trials) {
        int[] resultDistribution = new int[15];

        long startTime = System.nanoTime();

        for (int trial=1; trial<=trials; trial++) {
            board gameBoard = new board();
            gameBoard.createFreshState();
            connectedNode.setState(gameBoard);

            int movesTaken = 0;
            while (gameBoard.gameIsOver() == false) {
                connectedNode.refreshValue();

                String recommendation = connectedNode.getRecommendation();

                if (recommendation == null) {System.out.println(gameBoard); throw new Error ("Recommendation is null");}
                if (recommendation.equals("")) {System.out.println(gameBoard); throw new Error("Recommendation is none");}

                if (recommendation.equals("up")) {gameBoard.slideUp(true);}
                else if (recommendation.equals("down")) {gameBoard.slideDown(true);}
                else if (recommendation.equals("left")) {gameBoard.slideLeft(true);}
                else if (recommendation.equals("right")) {gameBoard.slideRight(true);}
                
                movesTaken++;
            }

            resultDistribution[gameBoard.getMaxTileValue() - 1]++;

            if (includeTrialResult == true) {System.out.println(trial + " trials completed (" + movesTaken + " moves)");}
            else {System.out.println(trial + " trials completed");}            
        }

        long endTime = System.nanoTime();
        long runTimeSeconds = (endTime - startTime) / 1_000_000_000;
        System.out.println("Completing " + trials + " trials took " + runTimeSeconds + " seconds");

        for (int idx=0; idx<15; idx++) {
            int tileSize = (int) Math.pow(2, (idx + 1));
            int resultCount = resultDistribution[idx];

            if (resultCount == 0) {continue;}

            System.out.println(String.format("%6s", tileSize) + ": " + resultDistribution[idx]);
        }
    }
}
