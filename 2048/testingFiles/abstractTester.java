package testingFiles;

import gameClasses.board;
import heuristics.abstractHeuristic;
import searchNodes.abstractNode;
import searchNodes.randomNode;

public abstract class abstractTester {

    protected abstractNode connectedNode = null;

    protected int[] testResults = new int[15];

    public void updateGoodRunRequirement(boolean requireGoodRuns) {this.demandGoodRuns = requireGoodRuns;}
    private boolean demandGoodRuns = true;
    protected int goodRuns = 0;
    private int goodRunThreshold = 1024;
    private int goodRunsTarget = 0;
    public void setGoodRunThreshold(int newThreshold) {this.goodRunThreshold = newThreshold;}
    public void setGoodRunTarget(int newTarget) {this.goodRunsTarget = newTarget;}

    public void updateNoFailureRequirement(boolean punishBadRuns) {this.demandNoFailures = punishBadRuns;}
    private boolean demandNoFailures = false;
    private int criticalFailureThreshold = 512;
    public void setCriticalFailureThreshold(int newThreshold) {this.criticalFailureThreshold = newThreshold;}

    private boolean printStatusUpdates = true;
    private boolean printResults = true;
    private boolean printDistribution = true;
    private boolean printNode = true;
    private boolean printHeuristic = true;

    public void disableStatusUpdates() {this.printStatusUpdates = false;}
    public void disableResults() {this.printResults = false;}
    public void disableResultDistribution() {this.printDistribution = false;}
    public void disableNodeDetails() {this.printNode = false;}
    public void disableHeuristicDetails() {this.printHeuristic = false;}
    public void disableAllPrints() {
        disableStatusUpdates();
        disableResults();
        disableResultDistribution();
        disableNodeDetails();
        disableHeuristicDetails();
    }

    public void enableStatusUpdates() {this.printStatusUpdates = true;}
    public void enableResults() {this.printResults = true;}
    public void enableResultDistribution() {this.printDistribution = true;}
    public void enableNodeDetails() {this.printNode = true;}
    public void enableHeuristicDetails() {this.printHeuristic = true;}
    public void enableAllPrints() {
        enableStatusUpdates();
        enableResults();
        enableResultDistribution();
        enableNodeDetails();
        enableHeuristicDetails();
    }

    public int getGoodRunCount() {return this.goodRuns;}

    public abstractNode getNode() {return this.connectedNode;}
    public void connectNode(abstractNode newNode) {
        newNode.connectHeuristic(connectedNode.getHeuristic());
        this.connectedNode = newNode;
    }

    public abstractHeuristic getHeuristic() {return this.connectedNode.getHeuristic();}
    public void connectNewHeuristic(abstractHeuristic newHeuristic) {
        if (connectedNode == null) {return;}
        connectedNode.connectHeuristic(newHeuristic);
    }

    // Tests the connected node for the given number of trials to see how well it does.
    public void fullGameTest(int trials) {
        if (connectedNode == null) {throw new Error("Cannot test without a connected node");}
        if (connectedNode.getHeuristic() == null) {throw new Error("Cannot test a node without a connected heuristic");}

        board gameBoard = new board();
        connectedNode.connectBoard(gameBoard);

        long startTime = System.nanoTime();
        int totalMoves = 0;
        int totalNodes = 0;

        prepareTrials();

        for (int trial=1; trial<=trials; trial++) {

            int goodRunsNeeded = goodRunsTarget - goodRuns;
            int trialsRemaining = trials - trial + 1;

            if (goodRunsNeeded > trialsRemaining && demandGoodRuns == true) {
                System.out.println("\nTest has " + goodRuns + " good runs after " + (trial - 1) + " trials.");
                System.out.println("Cannot clear target of " + goodRunsTarget + ", breaking early.");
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

            int rawTrialResult = gameBoard.getMaxTileValue();
            int trialResult = (int) Math.pow(2, rawTrialResult);

            if (trialResult < criticalFailureThreshold && demandNoFailures == true) {
                System.out.println("\nFailed to get a max tile of at least " + criticalFailureThreshold + ". Breaking early.");
                return;
            }

            endTrial(rawTrialResult, trialResult, trial, trials, trialRunTimeSeconds);
        }

        long endTime = System.nanoTime();
        long runTimeSeconds = (endTime - startTime) / 1_000_000_000;

        concludeTrials(trials, totalMoves, totalNodes, runTimeSeconds);
    }

    // private void beginTrial() {return;}

    private void endTrial(int rawTrialResult, int trialResult, int trial, int trials, long trialRunTime) {

        testResults[rawTrialResult - 1]++;
        if (trialResult >= goodRunThreshold) {goodRuns++;}

        int trialDivisor = trials / 10;
        if (printStatusUpdates == true && trialDivisor != 0 && trial % trialDivisor == 0) {
            System.out.println();
            System.out.print(trial + "/" + trials + " trials completed");
        }
    }

    // Resets testing information before beginning trials and prints relevant information.
    private void prepareTrials() {
        this.testResults = new int[15];
        this.goodRuns = 0;

        if (printNode == true) {
            System.out.println("\n=== Node Information ===");
            System.out.println(connectedNode);
        }

        if (printHeuristic == true && !(connectedNode instanceof randomNode)) {
            System.out.println("\n=== Heuristic Information ===\n" + connectedNode.getHeuristic());
        }

    }

    // Prints all relevant information that would print once all trials are completed.
    private void concludeTrials(int trials, int totalMoves, int totalNodes, long runTimeSeconds) {

        if (printResults == true) {
            System.out.println("\n=== Test Results ===");
            System.out.println("Games: " + trials);
            System.out.println("Total Moves: " + String.format("%,d", totalMoves));
            if (!(connectedNode instanceof randomNode)) {System.out.println("Total Nodes: " + String.format("%,d", totalNodes));}
            System.out.println("Runtime: " + runTimeSeconds + " seconds");
        }

        if (printDistribution == true) {printDistribution(testResults);}
    }

    // Prints out the given distribution of results
    protected void printDistribution(int[] resultArray) {
        System.out.println("\nMax tiles achieved: ");

        for (int idx=0; idx<resultArray.length; idx++) {
            int tileSize = (int) Math.pow(2, (idx + 1));
            int resultCount = resultArray[idx];

            if (resultCount == 0) {continue;}

            System.out.println(String.format("%6s", tileSize) + ": " + resultArray[idx]);
        }
    }

    public abstract void performTest();
}
