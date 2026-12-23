import searchNodes.*;
import testingFiles.nodeTester;
import testingFiles.parameterTester;

public class testSpace {
    public void main() {
        boolean testingParameters = true;
        boolean testingNode = false;

        samplingNode samplingNode = new samplingNode(0, 2);
        // pruningNode pruningNode = new pruningNode(0, 2);
        depthNode depthNode = new depthNode(0, 2);

        if (testingParameters == true) {

            int[] empty = new int[] {0, 2, 5};
            int[] mergable = new int[] {0, 2, 5};
            int[] increment = new int[] {0, 2, 5};
            int[] corner = new int[] {0};
            int[] maxTile = new int[] {10};
            int[] gameOver = new int[] {-1000};
            int[][] parameters = new int[][] {empty, mergable, increment, corner, maxTile, gameOver};

            parameterTester parameterTester = new parameterTester(parameters);
            parameterTester.connectNode(depthNode);
            parameterTester.updateTrials(100);
            parameterTester.performTest();
        }

        if (testingNode == true) {

            nodeTester nodeTester = new nodeTester(samplingNode, 2);
            nodeTester.performTest();
        }
    }
}
