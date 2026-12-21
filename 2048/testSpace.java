import searchNodes.*;
import testingFiles.heuristicTester;

public class testSpace {
    public void main() {
        boolean testingParameters = true;
        boolean testingNode = true;

        heuristicTester tester = new heuristicTester();

        samplingNode samplingNode = new samplingNode(0, 2);
        depthNode depthNode = new depthNode(0, 2);

        if (testingParameters == true) {
            int[] empty = new int[] {0, 1, 5};
            int[] mergable = new int[] {0, 1, 5};
            int[] increment = new int[] {0, 1, 5};
            int[] corner = new int[] {0};
            int[] maxTile = new int[] {0};
            int[] gameOver = new int[] {-1000};

            tester.connectNode(samplingNode);

            tester.testParameters(new int[][] {empty, mergable, increment, corner, maxTile, gameOver});
        }

        if (testingNode == true) {
            tester.testNode(samplingNode, 3, 100);
            tester.testNode(depthNode, 3, 100);
        }
    }
}
