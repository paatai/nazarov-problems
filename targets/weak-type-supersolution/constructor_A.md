Curated by Paata Ivanisvili

# N027, constructor A: working notes (first save, 21 December 2026, 22:35 PT) - NOT the final report

Status: explicit supersolution of size C Q log(1+Q) F/lambda found, hand proof and 4e7 random tests passed; write-up in progress.

S = 2Q, K = 84(Q+1)log(1+Q) + 4Q,
G(F,f,lambda,w,m) = K F + (1-lambda)^2 (3 w - (1+S|f|) w^2/(S^2 m) - m) - 42 m (1+S|f|) log(1+S|f|),
B_1 = min(w, G) for |f| <= 1/2, B_1 = w for |f| > 1/2;  B(F,f,lambda,w,m) = inf_{t>0} B_1(F/t, f/t, lambda/t, w, m).
B_1 is decreasing in m and, for fixed m, concave in all directions |d lambda| <= |d f| on m <= w <= 2Qm.
