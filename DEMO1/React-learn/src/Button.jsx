import { useDispatch } from "react-redux";
import { addMoney, removeMoney } from "./store.js";

export default function Button() {
  const dispatch = useDispatch();

  return (
    <div>
      <button onClick={() => dispatch(addMoney(1000))}>
        Add 1000
      </button>

      <button onClick={() => dispatch(removeMoney(500))}>
        Remove 500
      </button>
    </div>
  );
}