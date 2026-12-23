package gameClasses;

import java.util.ArrayList;

public class board {
    private tile[][] boardState;
    private int maxTile = 0;

    public board() {boardState = new tile[4][4];}

    public void createFreshState() {
        maxTile = 0; //Technically inaccurate when the tile gets spawned below, but it's insignificant.
        
        for (int row=1; row<=4; row++) {
            for (int col=1; col<=4; col++) {
                boardState[row - 1][col - 1] = new tile(row, col);
            }
        }

        spawnTile();
    }

    public tile getTile(int row, int col) {return boardState[row - 1][col - 1];}
    public tile getTile(int[] position) {return getTile(position[0], position[1]);}

    public void loadState(tile[][] newState) {
        this.maxTile = 0;
        for (int row=0; row<4; row++) {
            for (int col=0; col<4; col++) {
                tile tileLoading = newState[row][col];
                int valueLoading = tileLoading.getValue();

                if (valueLoading > this.maxTile) {this.maxTile = valueLoading;}

                this.boardState[row][col] = tileLoading;
            }
        }
    }
    public void loadState(int[][] newStateValues) {
        this.maxTile = 0;
        for (int row=1; row<=4; row++) {
            for (int col=1; col<=4; col++) {
                tile newTile = new tile(row, col);
                int newValue = newStateValues[row - 1][col - 1];

                newTile.setParentBoard(this);
                newTile.setValue(newValue);
                if (newValue > this.maxTile) {this.maxTile = newValue;}

                boardState[row - 1][col - 1] = newTile;
            }
        }
    }
    public tile[][] getState() {return this.boardState;}

    // Returns a copy of the board state
    public tile[][] copyState(board clonedBoard) {
        tile[][] clonedState = new tile[4][4];

        for (int rowIdx=0; rowIdx<=3; rowIdx++) {
            for (int colIdx=0; colIdx<=3; colIdx++) {
                tile clonedTile = this.boardState[rowIdx][colIdx].copyTile();
                clonedTile.setParentBoard(clonedBoard);
                clonedState[rowIdx][colIdx] = clonedTile;
            }
        }

        return clonedState;
    }

    // Returns a copy of the board
    public board copyBoard() {
        board clonedBoard = new board();
        clonedBoard.loadState(this.copyState(clonedBoard));
        clonedBoard.maxTile = this.maxTile;
        return clonedBoard;
    }

    // Slides the passed tile until it's done sliding
    public void slideTile(tile tileSliding, int rowIncrement, int colIncrement) {
        int rowSlidingInto = tileSliding.getRow() + rowIncrement;
        int colSlidingInto = tileSliding.getCol() + colIncrement;

        if (rowSlidingInto < 1 || rowSlidingInto > 4 || colSlidingInto < 1 || colSlidingInto > 4) {
            return;
        }

        tile tileSlidingInto = getTile(rowSlidingInto, colSlidingInto);

        // If the tile checking is empty, move the tile and go again
        if (tileSlidingInto.getValue() == 0) {
            tileSliding.slideInto(tileSlidingInto);
            slideTile(tileSlidingInto, rowIncrement, colIncrement);
        }

        // If the tiles have the same number and the tile checking has not already merged then merge them
        else if (tileSliding.getValue() == tileSlidingInto.getValue() && tileSlidingInto.getMergedStatus() == false) {
            tileSliding.mergeInto(tileSlidingInto);

            if (tileSlidingInto.getValue() > maxTile) {maxTile = tileSlidingInto.getValue();}
        }
    }

    // Slides all the tiles based on passed parameters
    public void slideTiles (int rowStart, int rowIncrement, int colStart, int colIncrement, int rowSlideIncrement, int colSlideIncrement) {
        int row = rowStart;
        int col = colStart;
        
        while (row >= 1 && row <= 4) {
            while (col >= 1 && col <= 4) {
                tile tileSliding = getTile(row, col);

                if (tileSliding.getValue() == 0) {
                    col += colIncrement;
                    continue;
                }

                slideTile(tileSliding, rowSlideIncrement, colSlideIncrement);
                col += colIncrement;
            }

            row += rowIncrement;
            col = colStart;
        }

        for (tile[] tileRow : boardState) {
            for (tile tile : tileRow) {
                tile.setMergedStatus(false);
            }
        }
    }

    public void slideUp(boolean spawnTile) {slideTiles(2, 1, 1, 1, -1, 0); if (spawnTile==true) {spawnTile();}}
    public void slideDown(boolean spawnTile) {slideTiles(3, -1, 1, 1, 1, 0); if (spawnTile==true) {spawnTile();}}
    public void slideLeft(boolean spawnTile) {slideTiles(1, 1, 2, 1, 0, -1); if (spawnTile==true) {spawnTile();}}
    public void slideRight(boolean spawnTile) {slideTiles(1, 1, 3, -1, 0, 1); if (spawnTile==true) {spawnTile();}}

    // Return true if sliding up is valid, false otherwise
    public boolean slideUpIsValid() {
        for (int row=2; row<=4; row++) {
            for (int col=1; col<=4; col++) {
                tile tileChecking = getTile(row, col);

                if (tileChecking.getValue() == 0) {continue;}

                if (getTile(row - 1, col).getValue() == 0 || getTile(row - 1, col).getValue() == tileChecking.getValue()) {
                    return true;
                }
            }
        }

        return false;
    }

    // Return true if sliding down is valid, false otherwise
    public boolean slideDownIsValid() {
        for (int row=1; row<=3; row++) {
            for (int col=1; col<=4; col++) {
                tile tileChecking = getTile(row, col);

                if (tileChecking.getValue() == 0) {continue;}

                if (getTile(row + 1, col).getValue() == 0 || getTile(row + 1, col).getValue() == tileChecking.getValue()) {
                    return true;
                }
            }
        }

        return false;
    }

    // Return true if sliding down is valid, false otherwise
    public boolean slideLeftIsValid() {
        for (int row=1; row<=4; row++) {
            for (int col=2; col<=4; col++) {
                tile tileChecking = getTile(row, col);

                if (tileChecking.getValue() == 0) {continue;}

                if (getTile(row, col - 1).getValue() == 0 || getTile(row, col - 1).getValue() == tileChecking.getValue()) {
                    return true;
                }
            }
        }

        return false;
    }

    // Return true if sliding down is valid, false otherwise
    public boolean slideRightIsValid() {
        for (int row=1; row<=4; row++) {
            for (int col=1; col<=3; col++) {
                tile tileChecking = getTile(row, col);

                if (tileChecking.getValue() == 0) {continue;}

                if (getTile(row, col + 1).getValue() == 0 || getTile(row, col + 1).getValue() == tileChecking.getValue()) {
                    return true;
                }
            }
        }

        return false;
    }

    // Returns true if the game is over, false otherwise
    public boolean gameIsOver() {
        if (slideUpIsValid() == true) {return false;}
        else if (slideDownIsValid() == true) {return false;}
        else if (slideLeftIsValid() == true) {return false;}
        else if (slideRightIsValid() == true) {return false;}
        return true;
    }

    // Returns an ArrayList containing the empty tiles
    public ArrayList<tile> getEmptyTiles() {
        ArrayList<tile> emptyTiles = new ArrayList<tile>();

        for (tile[] row : boardState) {
            for (tile tile : row) {
                if (tile.getValue() == 0) {
                    emptyTiles.add(tile);
                }
            }
        }

        return emptyTiles;
    }

    // Spawns a tile in the board
    public void spawnTile() {
        ArrayList<tile> validTiles = getEmptyTiles();

        int valueSpawning;
        if ((int) (Math.random() * 10) != 10) {valueSpawning = 1;}
        else {valueSpawning = 2;}

        // Get a random valid tile and update it's value
        validTiles.get((int) (Math.random() * validTiles.size())).setValue(valueSpawning);
    }

    // Spawns the given value at the given row and column
    public void spawnTile(int row, int col, int valueSpawning) {getTile(row, col).setValue(valueSpawning);}

    public int getMaxTileValue() {return maxTile;}

    public String toString() {
        String returnString = "";

        for (tile[] row : boardState) {
            for (tile tile : row) {
                returnString += String.format("%-6s", tile);
            }

            returnString += "\n";
        }

        return returnString;
    }
}
