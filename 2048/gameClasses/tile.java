package gameClasses;

public class tile {
    private board parentBoard;
    private boolean displayLog2 = false;
    private boolean hasMerged = false;
    private int value = 0;
    private int row;
    private int col;

    public tile(int row, int col) {setPosition(row, col);}
    public tile(int[] position) {setPosition(position);}

    public void incrementValue() {this.value++;}
    public void setValue(int newValue) {this.value = newValue;}
    public int getValue() {return this.value;} 

    // Returns a copy of the tile
    public tile copyTile() {
        tile clonedTile = new tile(this.getPosition());
        clonedTile.setDisplayLog2(this.getDisplayLog2());
        clonedTile.setValue(this.getValue());
        return clonedTile;
    }

    public void setRow(int newRow) {this.row = newRow;}
    public void setCol(int newCol) {this.col = newCol;}
    public void setPosition(int newRow, int newCol) {setRow(newRow); setCol(newCol);}
    public void setPosition(int[] newPosition) {setPosition(newPosition[0], newPosition[1]);}

    public int getRow() {return this.row;}
    public int getCol() {return this.col;}
    public int[] getPosition() {return new int[] {getRow(), getCol()};}

    public void setDisplayLog2(boolean display) {this.displayLog2 = display;}
    public boolean getDisplayLog2() {return this.displayLog2;}

    public void setMergedStatus(boolean newStatus) {this.hasMerged = newStatus;}
    public boolean getMergedStatus() {return this.hasMerged;}

    public void setParentBoard(board newParentBoard) {this.parentBoard = newParentBoard;}
    public board getParentBoard() {if (this.parentBoard == null) {throw new Error("Board not connected");} return this.parentBoard;}

    // Merges this tile into the passed tile
    public void mergeInto(tile tileMergingInto) {
        tileMergingInto.incrementValue();
        tileMergingInto.setMergedStatus(true);
        this.setValue(0);
    }

    // Slides this tile into the passed tile
    public void slideInto(tile tileSlidingInto) {
        tileSlidingInto.setValue(this.value);
        this.setValue(0);
    }

    public String toString() {
        String positionString = " at " + row + ", " + col;

        if (this.value == 0) {
            return "0" + positionString;
        }

        else if (displayLog2 == true) {
            return String.valueOf((int) Math.pow(2, this.value)) + positionString;
        }

        else {
            return String.valueOf(this.value) + positionString;
        }
    }
}