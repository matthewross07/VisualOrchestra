# Path-trace every frame with sonicray; forest, stream and rock follow frames.csv.   Rscript 03_render.R outdir width height spp [part nparts]
suppressPackageStartupMessages({library(sonicray); library(jsonlite)})
a <- commandArgs(TRUE); out <- a[1]; W <- as.integer(a[2]); H <- as.integer(a[3]); spp <- as.integer(a[4]); part <- if (length(a) > 4) as.integer(a[5]) else 1L; np <- if (length(a) > 5) as.integer(a[6]) else 1L
S <- path.expand("~/.cache/hb_film/scene/"); sc <- fromJSON(paste0(S, "scene.json"), simplifyVector = FALSE); N <- sc$N; dir.create(out, FALSE, TRUE)
rd <- function(n, k, what = "numeric") readBin(paste0(S, n), what, k, size = 4)
V <- matrix(rd("vert.f32", sc$nv*3), ncol = 3, byrow = TRUE); Nn <- matrix(rd("nor.f32", sc$nv*3), ncol = 3, byrow = TRUE); UV <- matrix(rd("uv.f32", sc$nv*2), ncol = 2, byrow = TRUE); TR <- matrix(rd("tri.i32", sc$nt*3, "integer"), ncol = 3, byrow = TRUE)
fld <- function(n) rd(paste0(n, ".f32"), N*N); STR <- fld("STR"); SD <- fld("SD"); speck <- fld("speck"); patch <- fld("patch"); sdist <- fld("sdist"); mask <- fld("mask")
tr <- matrix(rd("trees.f32", sc$ntree*10), ncol = 10, byrow = TRUE); nq <- nrow(tr)                    # x y z height conifer cut-order r1 r2 u v
ss <- function(x) { x <- pmin(pmax(x, 0), 1); x*x*(3-2*x) }; hex <- function(h) (col2rgb(h)[, 1]/255)^2.2
src <- paste(readLines(system.file("metal", "sonicray_pathtracer.metal", package = "sonicray"), warn = FALSE), collapse = "\n")
# ---- crown template: an icosahedron, subdivided once, lumpy for hardwoods and tapered for conifers
ph <- (1+sqrt(5))/2; iv <- rbind(c(-1,ph,0),c(1,ph,0),c(-1,-ph,0),c(1,-ph,0),c(0,-1,ph),c(0,1,ph),c(0,-1,-ph),c(0,1,-ph),c(ph,0,-1),c(ph,0,1),c(-ph,0,-1),c(-ph,0,1)); iv <- iv/sqrt(rowSums(iv^2))
fi <- matrix(c(0,11,5,0,5,1,0,1,7,0,7,10,0,10,11,1,5,9,5,11,4,11,10,2,10,7,6,7,1,8,3,9,4,3,4,2,3,2,6,3,6,8,3,8,9,4,9,5,2,4,11,6,2,10,8,6,7,9,8,1), ncol = 3, byrow = TRUE) + 1L
key <- new.env(); mid <- function(p, q) { k <- paste(sort(c(p, q)), collapse = "_"); if (!is.null(key[[k]])) return(key[[k]]); m <- iv[p, ] + iv[q, ]; iv <<- rbind(iv, m/sqrt(sum(m^2))); assign(k, nrow(iv), key); nrow(iv) }
f2 <- NULL; for (r in seq_len(nrow(fi))) { p <- fi[r, ]; a1 <- mid(p[1], p[2]); b1 <- mid(p[2], p[3]); c1 <- mid(p[3], p[1]); f2 <- rbind(f2, c(p[1], a1, c1), c(p[2], b1, a1), c(p[3], c1, b1), c(a1, b1, c1)) }
nvt <- nrow(iv); set.seed(3); lump <- matrix(1 + rnorm(nvt*8, 0, .17), ncol = 8)
kind <- 1L + (floor(tr[, 7]*8) %% 8L); con <- tr[, 5] > .5; yaw <- tr[, 8]*6.283
L <- as.numeric(lump[, kind]); ivx <- rep(iv[, 1], nq); ivy <- rep(iv[, 2], nq); ivz <- rep(iv[, 3], nq); C2 <- rep(con, each = nvt)
taper <- ifelse(C2, .12 + .88*(1-ivy)/2, 1); hx <- ivx*L*taper; hz <- ivz*L*taper; hy <- ifelse(C2, ivy, ivy*L)
ca <- rep(cos(yaw), each = nvt); sa <- rep(sin(yaw), each = nvt); rx <- hx*ca - hz*sa; rz <- hx*sa + hz*ca
hgt <- tr[, 4]; rad <- ifelse(con, hgt*.20, .27 + .15*tr[, 7]); top <- ifelse(con, .5, .29); base <- ifelse(con, .5, .68)
nx <- rx; ny <- ifelse(C2, .35 + 0*hy, hy*.9); nz <- rz; nl <- sqrt(nx^2+ny^2+nz^2)+1e-6; TN <- cbind(nx/nl, ny/nl, nz/nl)
# each crown takes one colour: a private texel block would be large, so crowns sample the canopy half of the atlas at their own spot
TU <- cbind(rep(tr[, 9], each = nvt), rep(tr[, 10], each = nvt)); TI <- matrix(rep(t(f2 - 1L), nq), ncol = 3, byrow = TRUE) + rep((0:(nq-1))*nvt, each = nrow(f2)) + nrow(V)
II <- rbind(TR, TI); storage.mode(II) <- "integer"; NN <- rbind(Nn, TN); UU <- rbind(UV, TU); X0 <- rep(tr[, 1], each = nvt); Y0 <- rep(tr[, 2], each = nvt); Z0 <- rep(tr[, 3], each = nvt); rm(TI, TN, TU)
crowns <- function(size) { s <- rep(size, each = nvt); r <- rep(rad, each = nvt)*pmin(1, .28 + s*.8); h <- rep(hgt, each = nvt)*s; cbind(X0 + rx*r, Y0 + h*(rep(base, each = nvt) + hy*rep(top, each = nvt)), Z0 + rz*r) }
row_of <- rep(0:(N-1), each = N)/N; col_of <- rep(0:(N-1), N); wallpx <- col_of < 45
d <- row_of + .012*sin(col_of*1.7) + .010*sin(col_of*.61 + 2)                          # wall: dark soil, pale till, then bedrock
wallc <- sapply(1:3, function(k) { x <- hex("#33261A")[k]; x <- x + (hex("#6B5238")[k]-x)*ss((d-.05)/.05); x <- x + (hex("#8A7B66")[k]-x)*ss((d-.13)/.05); x <- x + (hex("#4A4F5A")[k]-x)*ss((d-.24)/.03); x <- x + (hex("#12161F")[k]-x)*ss((d-.35)/.65)
  x*(1 + .10*sin(d*64 + col_of*.9)*(d > .26)) })
gcol <- sapply(1:3, function(k) hex("#31422A")[k]*(1 + .10*speck + .08*patch)); wet <- exp(-sdist/7)
sunv <- { az <- 138*pi/180; el <- 40*pi/180; 320*c(sin(az)*cos(el), sin(el), -cos(az)*cos(el)) }
cidx <- (pmin(pmax(round((1-tr[, 10])*N - .5), 0), N-1))*N + pmin(pmax(round((tr[, 9]-.5)*2*N - .5), 0), N-1) + 1
pal <- rbind(hex("#3A5F38"), hex("#466B3C"), hex("#557642"), hex("#677F48"), hex("#40653F"), hex("#4F6E3E")); tcol <- pal[1 + floor(tr[, 8]*6) %% 6, ]; tcol[con, ] <- rep(hex("#24473A"), each = sum(con))
tcol <- tcol*(.86 + .28*tr[, 7]); canopy <- matrix(rep(hex("#466B3C"), each = N*N), ncol = 3)
rr0 <- (cidx-1) %/% N; cc0 <- (cidx-1) %% N; for (dr in -1:1) for (dc in -1:1) { j <- pmin(pmax(rr0+dr, 0), N-1)*N + pmin(pmax(cc0+dc, 0), N-1) + 1; if (dr != 0 || dc != 0) canopy[j, ] <- tcol }; canopy[cidx, ] <- tcol
cown <- rep(NA_integer_, N*N); for (dr in -1:1) for (dc in -1:1) cown[pmin(pmax(rr0+dr, 0), N-1)*N + pmin(pmax(cc0+dc, 0), N-1) + 1] <- seq_len(nq); cown[cidx] <- seq_len(nq)
set.seed(9); wn <- (sin(col_of*.83 + row_of*9) + sin(col_of*.37 - row_of*17 + 1) + sin(col_of*1.9 + row_of*31))/3
F <- read.csv("~/.cache/hb_film/frames.csv"); sel <- which((F$k %% np) == (part-1L)); lastsize <- NULL; VV <- NULL
for (i in sel) { f <- F[i, ]; fn <- sprintf("%s/f%05d.u16", out, as.integer(f$k)); if (file.exists(fn)) next
  t0 <- Sys.time(); cutk <- ss((f$front - tr[, 6])/.05); gr <- ss((f$grow*1.3 - .30*tr[, 7])/1.0); size <- 1 - cutk*(1 - .09 - .56*gr)
  if (is.null(lastsize) || any(abs(size - lastsize) > 1e-4)) { VV <- rbind(V, crowns(size)); lastsize <- size }
  ord <- NULL; g <- gcol; cl <- max(0, ss((f$front)/1.0)) * (1 - .8*f$grow)
  # cleared ground: brown slash, revealed row by row as the trees go (same sweep direction as the trees)
  if (f$front > -.05) { if (!exists("ordg")) { xx <- (col_of - (N-1)/2)*sc$cell - sc$cx; zz <- (floor(row_of*N + .5) - (N-1)/2)*sc$cell - sc$cz; o <- xx*.5 + zz*.866; rg <- range(tr[, 1]*.5 + tr[, 3]*.866); ordg <- .80*(1 - (o - rg[1])/diff(rg)) + .10 }
    b <- ss((f$front - ordg)/.14)*(1 - .75*f$grow); sl <- hex("#5E4B39"); for (k in 1:3) g[, k] <- g[, k]*(1-b) + sl[k]*(1 + .30*speck + .10*patch)*b }
  s <- STR; blu <- hex("#2E86D8"); for (k in 1:3) g[, k] <- g[, k]*(1 - .25*wet)*(1-s*.95) + blu[k]*s*.95
  pul <- .80 + .20*sin(2*pi*(SD/160 + f$clk*.7)); glow <- s*pul*min(1, .80*f$q)
  bead <- .35 + .65*(.5 + .5*sin(2*pi*(SD/46 + f$clk*.8) + speck*.8))^2; amb <- s*bead*min(f$sol*1.5, 1.6)
  wr <- mask*0; if (f$rock > .01) wr <- ifelse(wallpx, f$rock*ss((d - .22)/.05)*(1 - ss((d-.34)/.6))*pmax(0, .30 + .70*wn)*(.55 + .45*sin(2*pi*(d*3 + f$t*.35) + col_of*.5)), 0)
  for (k in 1:3) g[wallpx, k] <- wallc[wallpx, k]; glow[wallpx] <- 0; amb[wallpx] <- wr[wallpx]; g <- pmin(pmax(g, .004), .9)
  yng <- hex("#66813F"); cn <- canopy; if (f$grow > 0) for (k in 1:3) cn[, k] <- cn[, k] + (yng[k] - cn[, k])*.45*(1 - ss((f$grow-.6)/.8))
  if (f$front > -.05) { bt <- cutk*(1 - ss(f$grow*2.2)); bt <- bt[cown]; br <- hex("#5A4632"); w <- !is.na(bt); for (k in 1:3) cn[w, k] <- cn[w, k] + (br[k]*(.7 + .6*tr[cown[w], 7]) - cn[w, k])*bt[w] }
  alb <- array(1, c(4, 2*N, N)); for (k in 1:3) { alb[k, 1:N, ] <- g[, k]; alb[k, N + 1:N, ] <- cn[, k] }
  riv <- array(0, c(2, 2*N, N)); riv[1, 1:N, ] <- glow; riv[2, 1:N, ] <- amb
  x <- sonicray:::cpp_upload_scene(VV, NN, UU, II, as.numeric(alb), 2L*N, N, as.numeric(riv), src, numeric(0)); t1 <- Sys.time(); from <- c(f$fx, f$fy, f$fz); at <- c(f$ax, f$ay, f$az)
  A <- sonicray:::cpp_render_ambient_and_aovs(x, from, at, 27, W, H, spp, 4); L1 <- sonicray:::cpp_render_multilight_batch(x, from, at, 27, W, H, spp, 2L, 50, matrix(c(sunv, 11, 900), 1))
  o <- rbind(matrix(A$amb, 3)/c(.043, .094, .251), matrix(L1, 3), as.numeric(A$mask), matrix(A$riv, 2)*rep(as.numeric(A$mask), each = 2))          # 9 channels: sky fill, sun, mask, stream, solute
  tmp <- paste0(fn, ".part"); writeBin(as.integer(pmin(sqrt(pmax(o, 0)/4), 1)*32767), tmp, size = 2); file.rename(tmp, fn)
  rm(x, A, L1, o); gc(FALSE); cat(sprintf("%d t=%.2f prep %.2fs gpu %.2fs\n", as.integer(f$k), f$t, t1-t0, Sys.time()-t1)) }
