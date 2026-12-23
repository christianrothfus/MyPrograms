package testingFiles;

import gameClasses.board;
import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.abstractNode;

import java.util.ArrayList;

// This tester takes a node and gets information about how the node.
// It evaluates how many total nodes the root node generates, as well as how long it takes to do so.
// This is done for each depth up to the given max depth.
// If the node does not already ahve a connected heuristic it is given a pre-defined heuristic instead.

public class nodeComplexityTester extends abstractTester {

    private ArrayList<String> testNames = new ArrayList<String>();
    private ArrayList<int[][]> testScenarios = new ArrayList<int[][]>();

    private ArrayList<ArrayList<Long>> timingResults = new ArrayList<ArrayList<Long>>();
    private ArrayList<ArrayList<Integer>> nodeResults = new ArrayList<ArrayList<Integer>>();

    private int maxDepth;

    public nodeComplexityTester(abstractNode nodeTesting, int maxDepth) {
        this.connectedNode = nodeTesting;
        this.maxDepth = maxDepth;
        loadScenarios();

        if (connectedNode.getHeuristic() == null) {
            customHeuristic defaultHeuristic = new customHeuristic(new int[] {5, 2, 0, -10, 10, -1000});
            connectedNode.connectHeuristic(defaultHeuristic);
        }
    }

    public void testScenario(int[][] scenario) {
        board board = new board();
        board.loadState(scenario);

        if (board.gameIsOver()) {System.out.println(board);}

        connectedNode.connectBoard(board);
        int nodeMaxDepth = connectedNode.getMaxDepth();

        long startTime = System.nanoTime();
        connectedNode.refreshValue();
        long finishTime = System.nanoTime();

        long runTimeMilliseconds = (finishTime - startTime) / (long) 1_000_000;
        int nodesCreated = connectedNode.getChildCount();

        timingResults.get(nodeMaxDepth - 1).add(runTimeMilliseconds);
        nodeResults.get(nodeMaxDepth - 1).add(nodesCreated);
    }

    public void performTest() {

        System.out.println("Testing the complexity of " + connectedNode);        

        for (int depth=1; depth<=this.maxDepth; depth++) {

            connectedNode.setMaxDepth(depth);
            timingResults.add(new ArrayList<Long>());
            nodeResults.add(new ArrayList<Integer>());

            for (int[][] scenario : testScenarios) {
                testScenario(scenario);
            }
        }

        for (int depth=1; depth<=this.maxDepth; depth++) {
            ArrayList<Long> depthTimings = timingResults.get(depth - 1);
            ArrayList<Integer> depthNodes = nodeResults.get(depth - 1);

            System.out.println("Depth " + depth);
            for (int idx=0; idx<depthTimings.size(); idx++) {
                System.out.println("    Scenario: " + testNames.get(idx));
                System.out.println("        Nodes Generated: " + depthNodes.get(idx));
                System.out.println("        Runtime: " + depthTimings.get(idx) + " ms\n");
            }
        }
    }

    private void loadScenarios() {
        // Note: The boards must be loaded in using the log_2 of the number (or 0) you wish to add.

        // 0 --> 0
        // 2 --> 1
        // 4 --> 2
        // 16 --> 4
        // 64 --> 6
        // 256 --> 8
        // 1024 --> 10
        // 4096 --> 12

        int[][][] scenarioBoards = new int[][][] {
            // This board represents an empty board with a single 2 in the middle area.
            {{0, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 0, 0}, {0, 0, 0, 0}},
            
            // This board represents a very tidy board arranged in a stair step pattern.
            {{11, 10, 9, 8}, {4, 5, 6, 7}, {0, 2, 0, 0}, {0, 0, 0, 0}},

            // This board represents a very cluttered board with few locations for the tiles to spawn.
            {{2, 3, 5, 1}, {1, 4, 6, 3}, {3, 5, 8, 1}, {1, 3, 2, 1}}
        };

        for (int[][] board : scenarioBoards) {
            testScenarios.add(board);
        }

        String[] scenarioNames = new String[] {
            "Near empty",
            "Organized",
            "Cluttered"
        };

        for (String name : scenarioNames) {
            testNames.add(name);
        }
    }
}
