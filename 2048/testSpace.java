import searchNodes.*;
import testingFiles.nodeTester;
import testingFiles.parameterTester;

public class testSpace {
    public void main() {
        boolean testingParameters = true;
        boolean testingNode = true;

        samplingNode samplingNode = new samplingNode(0, 3);
        pruningNode pruningNode = new pruningNode(0, 2);
        // depthNode depthNode = new depthNode(0, 2);

        if (testingParameters == true) {

            int[] empty = new int[] {5};
            int[] mergable = new int[] {0};
            int[] increment = new int[] {1};
            int[] corner = new int[] {0};
            int[] maxTile = new int[] {0};
            int[] gameOver = new int[] {-1000};
            int[][] parameters = new int[][] {empty, mergable, increment, corner, maxTile, gameOver};

            parameterTester parameterTester = new parameterTester(parameters);
            parameterTester.updateTrials(100);
            parameterTester.connectNode(samplingNode);
            parameterTester.performTest();
        }

        if (testingNode == false) {

            nodeTester nodeTester = new nodeTester(samplingNode, 2);
            nodeTester.performTest();
        }
    }
}
