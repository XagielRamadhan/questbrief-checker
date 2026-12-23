# Draft field form Portal (BELUM disubmit)

Kategori yang dituju: **Builders / Project** (Intelligent Contract).
Alternatif bila form menolak: Builders / Tools atau Tutorial, karena repo
ini juga menjelaskan pola deterministic + subjective check.

Catatan riset: halaman publik Portal (how-it-works) menyebut kontribusi
direview steward, acceptance rate 18,5%, repo diverifikasi lewat GitHub
OAuth, poin diberikan saat diterima. Field persis form "Submit a
contribution" ada di balik login akun Jule dan belum dilihat; daftar di
bawah ini field yang disiapkan berdasarkan kategori Builder di Portal
(Project, Content, Helper, Tools, Video, Blog/Article, Tutorial,
Infrastructure) dan harus dicocokkan dengan form asli sebelum submit.

## Judul

QuestBrief Checker: pre-check campaign drafts against mission rules with
an Intelligent Contract

## Deskripsi (draf, perlu persetujuan Jule)

I scored 0 twice in GenLayer's Rally campaign "Who Checks the AI?": once
for missing required elements that were only in the full brief, and once
for originality after reusing the brief's own suggested angle. Both
failures were knowable before submitting.

QuestBrief Checker is an Intelligent Contract that checks a campaign
post draft against its mission rules before the author spends points
submitting it. Deterministic rules (required mentions, forbidden
phrases, em dash, length) run as plain code and are unit-tested locally
with the real 0-score drafts as fixtures. Subjective rules (concrete
example? original angle or copied from the brief?) go to an LLM in a
non-deterministic block, and validators agree only on the PASS / REVISE /
FAIL label. The verdict and reasons are stored onchain.

Repo includes the contract, the pure-Python rule engine, 6 passing unit
tests, and a local demo that replays the three real drafts.

[PERLU JULE: tambahkan 2-3 kalimat personal di sini dengan kata-kata
sendiri sebelum submit.]

## Link yang akan diisi

- Repo GitHub publik: BELUM ADA (wajib, diverifikasi via GitHub OAuth)
- Contract address (Studionet/Bradbury): BELUM DEPLOY
- Demo: demo/run_demo.py di repo + DEMO_OUTPUT.txt; demo web belum ada
- Bukti test: TEST_RESULTS.txt (6 passed, 0 failed, lokal)

## Checklist sebelum submit

- [ ] Jule menulis/menyetujui bagian personal di README dan deskripsi
- [ ] Repo GitHub publik dibuat atas nama Jule, GitHub terhubung di Portal
- [ ] genvm-lint bersih
- [ ] Deploy ke Studionet/Bradbury, alamat kontrak + 1 transaksi
      check_draft nyata dicatat di README
- [ ] Field form asli dicocokkan (kategori, batas karakter, link wajib)
- [ ] Baru submit, lalu pantau review steward dan konversi Minggu
