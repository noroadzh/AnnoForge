# Design: yolo-txt-export

Normalize: cx=(x+w/2)/W, cy=(y+h/2)/H, nw=w/W, nh=h/H. Class index from label schema order else sorted label_ids. Response JSON with classes + per-image lines for easy download; web saves as `project-*-yolo.json`.
