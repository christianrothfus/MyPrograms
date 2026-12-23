import searchNodes.*;
import testingFiles.nodeComplexityTester;
import testingFiles.nodeEffectivenessTester;
import testingFiles.parameterTester;

public class testSpace {
    public void main() {
        boolean testingParameters = false;
        boolean testingNode = false;
        boolean testingComplexity = true;

        samplingNode samplingNode = new samplingNode(0, 2);
        pruningNode pruningNode = new pruningNode(0, 2);
        depthNode depthNode = new depthNode(0, 2);

        if (testingParameters == true) {

            int[] empty = new int[] {5, 6};
            int[] mergable = new int[] {2, 3};
            int[] increment = new int[] {0};
            int[] corner = new int[] {-10};
            int[] maxTile = new int[] {10};
            int[] gameOver = new int[] {-1000};
            int[][] parameters = new int[][] {empty, mergable, increment, corner, maxTile, gameOver};

            parameterTester parameterTester = new parameterTester(parameters);
            // parameterTester.connectNode(samplingNode);
            // parameterTester.performTest();
            // parameterTester.connectNode(pruningNode);
            // parameterTester.performTest();
            parameterTester.connectNode(depthNode);
            parameterTester.performTest();
        }

        if (testingNode == true) {

            nodeEffectivenessTester nodeTester = new nodeEffectivenessTester(samplingNode, 2);
            nodeTester.performTest();
        }

        if (testingComplexity == true) {
            nodeComplexityTester pruningTester = new nodeComplexityTester(pruningNode, 3);
            nodeComplexityTester depthTester = new nodeComplexityTester(depthNode, 3);

            pruningTester.performTest();
            depthTester.performTest();
        }
    }
}
