package testingFiles;

import heuristics.abstractHeuristic;
import heuristics.compositeHeuristics.customHeuristic;
import searchNodes.abstractNode;

// This tester takes a node and tests how well it can can perform.
// The tests are performed on each depth up to the max depth for the given number of trials (default 100).
// The node gets equipped a prescribed heuristic that can be modified.

public class nodeEffectivenessTester extends abstractTester {

    private int maxDepth;
    private int trials = 100;
    
    private abstractHeuristic heuristic = new customHeuristic(new int[] {5, 2, 0, -10, 10, -1000});

    public nodeEffectivenessTester(abstractNode nodeTesting, int maxDepth) {
        this.connectedNode = nodeTesting;
        this.maxDepth = maxDepth;

        nodeTesting.connectHeuristic(heuristic);

        disableResults();
        disableStatusUpdates();
        disableHeuristicDetails();
    }

    public void performTest() {
        System.out.println("BEGINNING NODE TEST");

        for (int depth=1; depth<=maxDepth; depth++) {

            if (depth < 3) {disableStatusUpdates();}
            else {enableStatusUpdates();}

            connectedNode.setMaxDepth(depth);
            fullGameTest(this.trials);
        }

        System.out.println("CONCLUDING NODE TEST");
    }

    // Overrides the function in the abstract class to also enable printing the heuristic information
    public void connectNewHeuristic(abstractHeuristic newHeuristic) {
        connectedNode.connectHeuristic(newHeuristic);
        enableHeuristicDetails();
    }

    public void updateTrials(int newTrials) {this.trials = newTrials;}
}
