import { PriorityQueue } from "../Glib/PriorityQueue";
import { Array2D, XY } from "../Glib/XY";
import { DataFull } from "../main";


const arr = Array2D.fromString(DataFull, undefined, false)
const start = arr.Find('S')!, end = arr.Find('E')!

class Move {
    constructor(
        public XY: XY,
        public Dist: num,
        public CheatStart: XY | undefined = undefined,
        public CheatEnd: XY | undefined = undefined,
        public Prev: Move | undefined = undefined) { }
    // getStr() { return this.XY.toString() }
} 

const Q = new PriorityQueue<Move>((a, b) => a.Dist < b.Dist)
Q.push(new Move(start, 0))

while (!Q.isEmpty()) {
    const m = Q.pop()!

    arr.Neighbours(m.XY).forEach(n => {
        const thisWay = dist[]
    })
}