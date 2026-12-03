# Agent Handoff V1

Status: ACTIVE

## Current State

- Project: Manifest_Cleaner
- Current mode: REVIEW
- Active phase: REVIEW
- Active role: COMMIT_STEWARD
- Active tranche: MC2-CARRIER-INTEGRATION-2026-12-03
- Next allowed move: Verify and push the merged VIMC NSG2640S and three-carrier repairs to origin/main. Port acceptance remains open.
- Parked operator checkpoint: none

## Seven-Step Control Chain

`INTAKE -> DESIGN -> SPEC -> WORK_ORDER -> BUILD -> REVIEW -> FREEZE`

This chain preserves seven governed decisions. A roadmap tranche may inherit
accepted evidence and enter at the earliest still-open stage; it does not need
to recreate all seven artifacts from zero. Record the inheritance and require
evidence for each applicable transition. A transition gate is not necessarily
a standalone independent-review artifact. `REVIEW` is the formal result
evaluation before `FREEZE`.

## Role Assignment

Roles are responsibilities, not provider names. One agent may hold several
roles only when each transition is recorded. Available roles are ORCHESTRATOR,
SPEC_AUTHOR, WORK_ORDER_AUTHOR, IMPLEMENTATION_WORKER, REVIEWER, REPAIR_WORKER,
CLOSER, COMMIT_STEWARD, and SESSION_SYNC_STEWARD. High-risk work requires an
independent reviewer.

## Completed

- Roadmap milestones M01, M11, M12, M21, M22, M31 and M41 are VERIFIED. See docs/reviews/ROADMAP_1_2_REVIEW.md.
- MC51–MC54 were implemented and checked through 1.2.5. The local Windows build and the five-manifest replay covered 788 rows, zero blocking errors and three warnings.

## Open Work

- Independent REVIEWER assessment of the 1.2.6 worker return and the weight warning evidence.
- M32 is IMPLEMENTED_UNPROVED pending a clean/offline Windows machine check and Port import acceptance. M42 is BLOCKED pending a new carrier and accepted input/output evidence.
- Confirm the interpretation of dot-grouped kg with operations. The two documented VOSCO EMPTY/gross weight discrepancies also await source confirmation.

## Claim Boundary

This handoff records initial project state only. It does not claim that any
feature, test, release, deployment, or provider integration is complete.

## CVF Agent Declaration and role transitions

Project Manifest_Cleaner, pinned public Core b6d5a51a1e90c1c03426baa3d355834089ac652a, WORK_ORDER, ceiling R2, live evidence required for provider claims. Orchestrator active, this handoff active, next step is independent activation assessment, no parked operator checkpoint. Bootstrap read model absent, BOOTSTRAP_MIGRATION_PENDING. Operator authorized sibling setup and roadmap. Roadmap intake/design and bounded specification incorporated into WO_MC_ROADMAP. Orchestrator recorded the SPEC_AUTHOR and WORK_ORDER_AUTHOR transitions and returned to ORCHESTRATOR for admission. The reviewer remains independent.

Initial checkout of the disposable bootstrap Core stopped at a Windows path length limit. The final destination did not yet exist. Local longpaths allowed the same exact commit checkout to complete; Core and wrappers in the actual workspace were preserved.

## Dispatch acknowledgment

Project Manifest_Cleaner, pinned Core b6d5a51a, BUILD, Orchestrator, risk ceiling R2, live evidence required for provider claims. Independent reviewer accepted the actual invocations and independence for the exact packet. Pre-dispatch passed seven controls and activation is CURRENT_ASSESSED. Work order docs/work_orders/WO_MC_ROADMAP.md. No parked operator checkpoint for selected work. Next move is implementation in disjoint slices.

Material-SHA marker: 9c7e68eb76facead1a90e0ce2be5aed0fbf769d4.

## Bàn giao 1.2.0

Implementation workers returned their changes and focused results. Astra 6.2 Medium independently reviewed the product logic and rechecked all material findings after repair. Orchestrator integrated the verified revision, ran Windows build and EXE flow, then recorded role transitions as commit steward and session-sync steward. Project returns to ORCHESTRATOR in REVIEW. Use ROADMAP.md and docs/reviews/ROADMAP_1_2_REVIEW.md. M32/M42 remain open.

## Legacy compatibility intake

CVF Agent Declaration: Manifest_Cleaner, pinned Core b6d5a51a at workspace sibling, WORK_ORDER, ceiling R2, live evidence required for provider claims, ORCHESTRATOR, current handoff, independent review next, no parked checkpoint. Bootstrap read model absent. Operator reported business-data mismatch on the local build. Orchestrator recorded SPEC_AUTHOR and WORK_ORDER_AUTHOR transitions for MC2 and returned to ORCHESTRATOR. Read-only source comparison established the initial evidence.

## Legacy compatibility dispatch

ORCHESTRATOR, BUILD, pinned Core b6d5a51a, risk ceiling R2, live provider evidence required if claimed. New action reviewed independently. Packet WO_MC_LEGACY_COMPAT and recorded diagnostic. Prior release baseline 81d424c9. Material-SHA marker for this action: f3b5aea486fc717c086545831bb5df4030ef5e82. Next move: dispatch isolated carrier work. Operator checkpoint: none.

## Bàn giao 1.2.1

Sol và Terra bàn giao hai bản sửa parser, cùng kiểm tra hồi quy bằng dữ liệu giả lập. Astra kiểm độc lập bản cuối và xác nhận kết quả MC51–MC53 theo dữ liệu có sẵn. Orchestrator kiểm bộ nguồn, EXE Windows và xuất Excel thử, rồi ghi các vai trò commit steward và session-sync steward. Chi tiết tại docs/reviews/LEGACY_COMPAT_REVIEW.md. Project quay lại ORCHESTRATOR trong REVIEW. Trọng lượng thiếu, xung đột F/E của VOSCO và thử nghiệm tại Cảng cần bằng chứng nghiệp vụ tiếp theo.

## Hiển thị seal trên bảng Container

CVF Agent Declaration. Manifest_Cleaner, Core ../.Controlled-Vibe-Framework-CVF at b6d5a51a1e90c1c03426baa3d355834089ac652a. Active handoff and project REVIEW phase rehydrated, ORCHESTRATOR active, risk ceiling R2, live provider evidence required if claimed, no parked operator checkpoint. Bootstrap read model absent. Operator reported the missing column in the 1.2.1 delivery. Scoped GUI correction uses synthetic data at R1 under MC54 and the existing work order. Review and pre-dispatch checks passed before the bounded BUILD. Next move is to render the existing Seal_No field, verify it in native Tk and package a separate EXE.

Bản 1.2.2 đưa Số niêm chì ngay sau Số container. Tk trên Windows đã được kiểm với mẫu giả lập cả ba hãng, gồm seal có số 0 đầu và sau chỉnh sửa. Astra kiểm độc lập cột mới và chạy xuất Excel VIMC 16 cột với hai trường seal dạng chuỗi. 229 unittest và 94 SHA-256 nguồn đạt. EXE tại dist/1.2.2/ManifestCleaner khởi động và đóng bình thường. SHA-256 EXE ba8963ad9e0e8cbadf448ba9ab408835816a08a65db549f33abc04310c9e0563. Đã kiểm lại SHA-256 của EXE 1.2.1. Project quay lại REVIEW và giữ các mục nghiệm thu đang mở.

## VOSCO continuation weights reported by operator

CVF Agent Declaration. Manifest_Cleaner, sibling Core ../.Controlled-Vibe-Framework-CVF at b6d5a51a1e90c1c03426baa3d355834089ac652a. Project remains in REVIEW with a bounded MC52/MC54 repair, ORCHESTRATOR active, ceiling R2, live provider evidence required if claimed, no parked checkpoint. Bootstrap read model absent. Doctor 29/29. Operator supplied the overlooked source coordinate. Audited the failed row-only search against the XLS records and merge ranges. K578 and O578 hold the thirty entries, S578 has twenty weights, and the same bill ends before row 641. S618 is a separate source cell with ten weights and the total. Next move is a bounded VOSCO parser correction under existing authority, synthetic regression, independent review and isolated build. Data remains local.

Bản 1.2.3 đọc đủ 30 trọng lượng của vận đơn từ S578 và S618, cộng đúng 531,02 tấn. Terra sửa bộ đọc và Astra kiểm độc lập các ca ranh giới cùng vận đơn. Xuất thử bằng giao diện Tk với file gốc đạt 309 dòng, 16 cột, không lỗi chặn xuất. Kiểm 233 ca và 94 mục SHA-256 đạt. EXE 1.2.3 khởi động và đóng bình thường, SHA-256 e0f985294fdea05f490a1cb1a01b528841e65363193c4cb76509af18d119f1db. Đã xác minh lại SHA-256 bản 1.2.2. File xuất và JSON ở dist/1.2.3/exports. Project ở REVIEW cho các ngoại lệ F/E và nghiệm thu Cảng.

## Quy tắc nhận khai báo trọng lượng và seal

CVF Agent Declaration. Manifest_Cleaner, sibling pinned Core b6d5a51a1e90c1c03426baa3d355834089ac652a, active REVIEW handoff, ORCHESTRATOR, ceiling R2, live provider evidence required for provider claims, no parked checkpoint, bootstrap read model absent. Operator supplied the business authority for gross weight and recording the original seal until physical yard verification. Under the existing carrier compatibility and release scope, next move is to update the three adapters and shared normal processing, retain existing review history, validate locally, obtain independent review and create a separate Windows build. No Port system mutation or source workbook writes.

Bản 1.2.4 áp dụng gross khi đọc mới cho cả ba hãng và ghi seal theo khai báo. Phiên cũ giữ kết quả và quy ước đã lưu. Terra và Sol sửa từng bộ đọc, Astra kiểm độc lập các ca mơ hồ và dữ liệu thực tế. Kiểm 246 ca cùng 94 mục SHA-256. Xuất thử 788 dòng từ năm manifest thật, xác minh hai cột seal dạng văn bản và mở lại JSON. EXE 1.2.4 khởi động và đóng bình thường, SHA-256 ac304e60d526ee320b6932d1275ceb1d26ec20b4211aa2f1bc30529bd1291295. Đã kiểm lại SHA-256 bản 1.2.3. Project ở REVIEW cho các ngoại lệ F/E và nghiệm thu nhập Cảng.

## Warning and edit-dialog audit

CVF Agent Declaration. Manifest_Cleaner, ../.Controlled-Vibe-Framework-CVF at b6d5a51a1e90c1c03426baa3d355834089ac652a, REVIEW to bounded BUILD, ORCHESTRATOR, R2 ceiling, live provider evidence required for governance claims. Active handoff rehydrated, no parked checkpoint. Under MC51–MC54 inspect the supplied bill, assess warnings and notes across adapters and common UI/export, repair the inaccessible save controls, replay local samples and refer the result for independent review.

Bản 1.2.5. Terra sửa cách tính số lượng và thông báo trọng lượng VOSCO. Sol sửa cửa sổ đối chiếu trên Windows. Orchestrator sửa kiểm tra chung, VINAFCO, trùng VIMC và ghi chú xuất. Astra đã kiểm độc lập các thay đổi cuối. Bộ kiểm tra phát hành đạt 266 ca và 94 SHA-256. Năm manifest thật cho 788 dòng với 0 lỗi chặn, 3 cảnh báo. EXE 1.2.5 đã khởi động và đóng thành công trên Windows, SHA-256 484a9170e3e7643c7469c8d2e67a61cadad946e23d75409e17e31460cafd7aa7. Bản xuất VOSCO và JSON tại dist/1.2.5/exports, đã đối chiếu lại qua đường xuất GUI. Phiên 1.2.3 đã lưu từ nội dung nguồn có SHA-256 khác file thật hiện tại nên bộ kiểm tra nguồn từ chối mở lại. Các phiên mới đã mở lại thành công. Project ở REVIEW, ORCHESTRATOR, tiếp tục đối chiếu hai dòng EMPTY khi có chứng từ bổ sung và xác nhận nhập Cảng.

## 1.2.6 rà trọng lượng và đồng bộ hồ sơ

CVF Agent Declaration. Manifest_Cleaner, Core ../.Controlled-Vibe-Framework-CVF tại b6d5a51a1e90c1c03426baa3d355834089ac652a. Tranche được giao cho IMPLEMENTATION_WORKER theo docs/work_orders/WO_MC_LEGACY_COMPAT.md (MC52, MC54). Rủi ro R2 do kiểm manifest thật cục bộ. Bằng chứng sống cho kết luận quản trị CVF là YES. Handoff này đang active, trạng thái project REVIEW, không có checkpoint đang chờ. Activation CURRENT_ASSESSED, Doctor 29/29, BOOTSTRAP_MIGRATION_PENDING. Chạy pre-dispatch trước BUILD. Trả working tree, kết quả kiểm thử và các điểm còn mở cho REVIEWER độc lập.

Worker return 1.2.6. Hai cảnh báo đọc từ trọng lượng hiện tại và ô nguồn. VINAFCO dùng cấu hình vỏ theo kích cỡ và loại lạnh. VOSCO dùng bảng của hãng, VIMC tham chiếu bảng VOSCO theo cỡ vật lý. Với ô VINAFCO cũ thiếu dấu vết kiểu ô, chỉ phát hiện dấu chấm khi còn đủ bằng chứng là chuỗi nguồn. Mở lại phiên v2 giữ chỉnh sửa và xác nhận. Trọng lượng đã sửa vẫn sinh cảnh báo dưới vỏ nếu còn dưới ngưỡng và chưa xác nhận lại.

Pre-dispatch đạt 7/7. Kiểm thử nguồn tăng từ 266 lên 274, checksum từ 94 lên 95. Cùng năm manifest cục bộ cho 788 dòng, 0 lỗi chặn và 3 cảnh báo trước và sau, khớp dữ liệu nghiệp vụ xuất và SHA-256 nguồn. Dữ liệu thật ở dist. Các mẫu hồi quy trong Git dùng dữ liệu tổng hợp. Bước tiếp theo là REVIEWER độc lập kiểm working tree và bằng chứng cơ học trong .cvf/runtime/v126. HEAD tại 199fc919a86051b83c4c8d77827b9ff17406d367, bản 1.2.6 ở working tree.

Lượt gate đầu lưu tại .cvf/runtime/v126/*.initial-failure.json. pr-ci và worker-return cùng trả `COV_BLOCK_REQUIRED @ docs/roadmaps/MANIFEST_CLEANER.md: milestone coverage admission refused`. Tổng thời gian thực thi hai lệnh 2,4 giây. Điểm lỗi là hồ sơ roadmap, sau khi kiểm thử sản phẩm đã đạt. Đã đối chiếu candidate list, required_artifact, validate_text và đăng ký MC1. Khi roadmap được sửa, gate bắt buộc có đúng một khối coverage. Roadmap này chưa có khối đó, nên gate từ chối trước bước so hash của mục tiêu chí. Sửa giới hạn trong mục mới bằng coverage tham chiếu pin MC1 và bằng chứng review hiện có. Kiểm hash tiêu chí trước và sau, rồi chạy lại cả hai gate. Reviewer độc lập nhận kết quả và quyết định bước tiếp theo.

Sau bổ sung khối coverage dùng kết quả review đã có, pr-ci và worker-return đều PASS, gồm CVF-DG-COV-01. Mục tiêu chí giữ SHA-256 dcd00c7073a34231c8d5e65c45a0b0b2aaff980f18c5c57eb0cd3f138928e463. Gate pr-ci chạy cục bộ với base và head tại HEAD, kèm kiểm working tree. Hồ sơ phát hành kiểm các đường dẫn có sẵn trong PACKAGE_MANIFEST.sha256 và test mới. Cả hai kết luận acceptance của snapshot coverage để PENDING.

## Review độc lập 1.2.6

CVF Agent Declaration. Manifest_Cleaner, Core ../.Controlled-Vibe-Framework-CVF tại b6d5a51a1e90c1c03426baa3d355834089ac652a, REVIEW, REVIEWER độc lập với worker 1.2.6, rủi ro R2, bằng chứng provider live chỉ áp dụng khi có tuyên bố quản trị AI, không có checkpoint đang chờ. Activation CURRENT_ASSESSED.

Reviewer chạy lại bộ kiểm thử, pr-ci 8/8 và năm manifest thật cục bộ: 788 dòng, 0 lỗi chặn, 3 cảnh báo cũ, không có cảnh báo mới. Phát hiện duy nhất cần sửa: hai cảnh báo mới không tôn trọng xác nhận cả dòng, khác mọi cảnh báo khác và khác nội dung hộp thoại Đã đối chiếu.

Reviewer-local repair theo quyết định của operator chọn hành vi nhất quán. reviewerLocalRepairBasis: xác nhận dòng xóa GROSS_WEIGHT_BELOW_TARE và KGS_DOT_GROUPING như các cảnh báo khác, sửa dòng sau đó kiểm lại. unchangedObjective YES, unchangedDesign YES, unchangedPaths YES, unchangedAuthority YES, unchangedEffects YES, unchangedCommitOwner YES, evidenceDetermined YES. Đổi manifest_cleaner/engine.py, một ca hồi quy trong tests/test_weight_warnings.py, câu hướng dẫn README và checksum. Còn mở ngoài lượt này: bảng vỏ VIMC đang dùng chung module VOSCO, cần tách sang module chung ở lượt sau. Chưa commit và chưa build EXE 1.2.6.

## Commit 1.2.6

Operator yêu cầu commit bản 1.2.6. Orchestrator ghi chuyển vai sang COMMIT_STEWARD và SESSION_SYNC_STEWARD. Cập nhật IMPLEMENTATION_STATUS với giới hạn đã biết của 1.2.6. Chạy pre-commit gate trên đúng thay đổi đã stage, rồi commit cục bộ phần sản phẩm, kiểm thử, hồ sơ và continuity trong một commit. Biên nhận gate và bảng đối chiếu manifest thật nằm ở .cvf/runtime/v126, ngoài Git. Chưa build EXE 1.2.6. Project trở lại ORCHESTRATOR trong REVIEW. Bước tiếp theo là build EXE 1.2.6 tách riêng, sau đó giao tranche 1.2.7 giao diện.

Operator đổi thứ tự sau commit 6db5432: không build EXE 1.2.6 riêng. Bước tiếp theo là tranche 1.2.7 giao diện trên nền 1.2.6. Sau khi 1.2.7 qua review độc lập mới build một EXE duy nhất, rồi kiểm luồng Windows trên bản đó.


## 1.2.7 giao diện

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER, project REVIEW, tranche BUILD sau pre-dispatch. Pinned Core ../.Controlled-Vibe-Framework-CVF tại b6d5a51a1e90c1c03426baa3d355834089ac652a. Work order docs/work_orders/WO_MC_LEGACY_COMPAT.md, MC54. Rủi ro R1 vì chỉ dùng mẫu tổng hợp trong samples/, trần project R2. Activation CURRENT_ASSESSED, Doctor 29/29, BOOTSTRAP_MIGRATION_PENDING. Live evidence required YES cho tuyên bố quản trị CVF. Handoff này active, không có checkpoint đang chờ. Bước tiếp theo là pre-dispatch, đo giao diện hiện tại, sửa giao diện và trả kết quả cho REVIEWER độc lập. Nguồn thiết kế do operator chỉ định dùng để tham chiếu, ngoài Core đã ghim.

Đo trước bằng Win32 PrintWindow trên mẫu tổng hợp. Lần chạy tập trung đầu tiên trên mã mới mất khoảng 2,9 giây, 16 lỗi từ hai điểm của fixture: fake widget trả None cho winfo_fpixels và đối tượng app dựng qua __new__ chưa có state giao diện mới. Cửa sổ Tk thật đã mở mẫu VIMC và lưu ảnh. Audit kiểm fixture và trace riêng từng điểm trước lượt sửa: bổ sung hành vi geometry/font và state vào fixture, không thêm nhánh giả lập vào mã chạy. Harness cũ gặp invalid command name ..._poll khi hủy nhiều root liên tiếp, cần hủy lịch after được đăng ký trước khi đóng root. Ảnh bước đầu cũng cho thấy viền nút và chiều cao tab cần hiệu chỉnh theo style clam.

Lượt tập trung thứ hai mất khoảng 5,7 giây, còn hai lỗi. Trace cho thấy fake notebook không trả index và bản chuyển vùng tra nguồn đã dời chỗ sử dụng detail mà chưa tạo widget. Xác nhận hai nguyên nhân qua đọc đúng hàm, sửa thiết lập fake notebook và khôi phục vùng đọc nguồn có scrollbar, rồi kiểm lại với Windows Tk thật. Ảnh bảng chính sáu cấu hình đã chụp được ở lượt này.

Kiểm vòng đời harness tạo nhiều app trên một Tk root phát hiện callback Configure giữ nhãn đã hủy. Lệnh mất khoảng 7,8 giây và gọi được các nút, nhưng log TclError nên bằng chứng chưa sạch. Audit theo trace: nhãn đếm đặt trực tiếp trên root, binding trên root sống lâu hơn nhãn và chạy từ các Configure của con. Cho nhãn cùng binding nằm trong frame được hủy cùng nhau, lọc event theo đúng parent và chạy lại harness có kiểm log.

Các trace hình học, focus và bốn hộp thoại sáng đã chạy đúng sau sửa binding. Probe trạng thái đầu tiên trả AssertionError và TypeError khi so giá trị Tcl/dọn timer, tổng khoảng 1,2 giây. Đọc riêng mode, số liệu và nhãn xác nhận state đúng. Probe sửa để đổi mode sang chuỗi và hủy root, chạy lại đạt, xác nhận mở, đang đọc, lỗi và hai cột giãn.

Worker return 1.2.7. Mã Tk bố trí lại main và bốn hộp thoại, kích hoạt ngữ cảnh Per-Monitor V2 trước Tk. Chạy ảnh và geometry trên Windows 125%, mô phỏng thêm 100/150% bằng Tk. Hồ sơ và 12 ảnh tổng hợp ở docs/reviews/ui-1.2.7/README.md. 277 test và 108 SHA-256 đạt. Giữ project ở REVIEW, bản mới nằm trong working tree c9cb81f để REVIEWER độc lập. Chưa có bản đóng gói trong lượt này.

### 1.2.7 bổ sung danh sách và chi tiết

CVF Agent Declaration. IMPLEMENTATION_WORKER, MC54, docs/work_orders/WO_MC_LEGACY_COMPAT.md, cùng tranche 1.2.7 và project REVIEW. Core b6d5a51a1e90c1c03426baa3d355834089ac652a tại ../.Controlled-Vibe-Framework-CVF, CURRENT_ASSESSED, live evidence YES cho tuyên bố quản trị CVF, không có checkpoint. R2 chỉ vì chạy đọc năm manifest thật tại dist, ảnh và hồi quy chia sẻ chỉ dùng mẫu tổng hợp. Thiết kế do operator giao, kèm chỉ dẫn gốc SHA-256 802b773bd8bc2aeb19fe0e29e589fac85001e11af4a6f6e45e4a634ef05b3341. Chạy gate, chụp baseline, sửa UI và trả bằng chứng cho REVIEWER.

Kiểm tập trung đầu sau bổ sung test mất 8,2 giây, phát hiện hai nguyên nhân độc lập. `TypeError: bad operand type for unary +: '_patch'` xuất hiện ba ca do ký tự nối dòng lọt vào bản vá test. Clipboard mất số 0 đầu vì `Treeview.item()` chuyển chuỗi số thành int qua tiện ích Python. Đã tái hiện VIMC 001235 thành 1235. Lượt sửa tiếp đọc từng ô qua API chuỗi Tk và dùng with có ngoặc cho test. So lại giá trị TSV và XML của ba hãng trước worker return.

Lượt kiểm tập trung có test minsize mất 5,1 giây. Cả ba tỷ lệ trả `AssertionError: 0 is not true : .!notebook.!frame2.!frame2.!frame.!frame2.!text`. Probe Tk mất 2,4 giây, xác nhận panel được mở nhưng chỉ còn 51/61/83 px cho tiêu đề, nội dung cuộn và hàng nút. Điều chỉnh chiều cao tối thiểu để thấy vùng nội dung và kiểm lại cả ba tỷ lệ. Cửa sổ tiếp tục giới hạn theo màn hình.

Worker return bổ sung 1.2.7. Activation CURRENT_ASSESSED và pre-dispatch PASS 7/7. Mã trình bày 84 tiêu đề, nhóm theo mã, chi tiết có nguồn, bộ lọc mức, Ctrl+C và mở thư mục kết quả. Kiểm phát hành PASS 281 test và 137 đường dẫn SHA-256. Năm manifest thật chạy chỉ đọc 788 dòng, 0 lỗi chặn, 3 cảnh báo, khớp trước bổ sung và SHA-256 nguồn. Ba mẫu tổng hợp giữ nguyên byte nội dung ô Excel và thông báo trong JSON sau luồng GUI. 24 ảnh bổ sung lấy từ samples. Thiết kế, bảng ánh xạ, giới hạn hủy và kế hoạch thử tại Cảng có trong hồ sơ. Log và biên nhận gate bổ sung ở .cvf/runtime/v127/supplement. Chuyển REVIEWER độc lập, HEAD c9cb81f282d4c1c5d8ad0ebef6a999e1ba42025a, không commit hoặc build EXE.

### Review độc lập 1.2.7

CVF Agent Declaration. Manifest_Cleaner, Core ../.Controlled-Vibe-Framework-CVF tại b6d5a51a1e90c1c03426baa3d355834089ac652a, REVIEW, REVIEWER độc lập với worker 1.2.7, rủi ro R2 do đọc manifest thật cục bộ, không có checkpoint đang chờ, activation CURRENT_ASSESSED.

Kết quả và reviewer-local repair ghi tại docs/reviews/ui-1.2.7/README.md, mục Review độc lập. reviewerLocalRepairBasis: cột định danh cắt B/L và seal thật, cách sửa xác định từ số đo. unchangedObjective YES, unchangedDesign YES, unchangedPaths YES, unchangedAuthority YES, unchangedEffects YES, unchangedCommitOwner YES, evidenceDetermined YES. Đổi manifest_cleaner/gui.py, tests/test_gui_v110.py, hồ sơ review và checksum. Chưa commit và chưa build EXE.

Operator yêu cầu sửa hết các điểm còn lại của review 1.2.7 và bỏ dòng "Đang dùng" trên màn chính. Agent review ghi chuyển vai sang REPAIR_WORKER cho lượt sửa giao diện R1, trong cùng work order MC54, không đổi engine, exporter hay đầu ra. Chi tiết ở docs/reviews/ui-1.2.7/README.md, mục Sửa theo yêu cầu operator. Operator xác nhận không cần thử giao diện riêng trên máy ở Cảng vì EXE chạy offline như nhau. Nghiệm thu nhập Cảng của M32 vẫn mở. Chưa commit và chưa build EXE.

## Commit và build 1.2.7

Operator yêu cầu commit 1.2.7 rồi build EXE. Orchestrator ghi chuyển vai sang COMMIT_STEWARD và SESSION_SYNC_STEWARD, cập nhật IMPLEMENTATION_STATUS, chạy pre-commit trên phần đã stage và commit cục bộ. Sau commit, build EXE duy nhất từ đúng commit đó vào dist/1.2.7/ManifestCleaner, giữ nguyên các bản build cũ. Kết quả build và chạy thử ghi ở docs/reviews/ui-1.2.7/README.md.

Build 1.2.7 hoàn tất tại dist/1.2.7/ManifestCleaner, SHA-256 EXE 0dc136197c0e4d6a15eb335206b06a26e75e87e7ae01171b4c90b256aed652e0. EXE khởi động, mở mẫu VOSCO và xuất thành công. Script chạy thử hai lần ghi nhầm cặp file mẫu vào Manifest Cleaner Final/VOSCO qua hộp thoại lưu; reviewer đã xóa và kiểm repo đó sạch. Phát hiện mở: hộp thoại xuất và lưu đối chiếu không đặt thư mục ban đầu. Project về ORCHESTRATOR trong REVIEW. Bước tiếp theo: sửa thư mục ban đầu của hộp thoại lưu, và nghiệm thu nhập Cảng theo M32.

Operator yêu cầu sửa thư mục mặc định của hộp thoại lưu và đổi nhãn "Xuất file nhập Cảng" thành "Xuất file Manifest". Orchestrator ghi chuyển vai REPAIR_WORKER cho lượt sửa giao diện R1 này trong cùng work order MC54, không đổi engine, exporter hay đầu ra. Kết quả ở docs/reviews/ui-1.2.7/README.md. Commit cục bộ theo yêu cầu operator với vai COMMIT_STEWARD, chưa build. Operator sẽ tự kiểm rồi build EXE.


## Đối chiếu ba cặp Manifest ngày 25-11-2026

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER trong lượt BUILD giới hạn, trạng thái project REVIEW, work order docs/work_orders/WO_MC_LEGACY_COMPAT.md MC51, MC52 và MC54. Core ../.Controlled-Vibe-Framework-CVF tại b6d5a51a1e90c1c03426baa3d355834089ac652a, risk R2, live YES cho tuyên bố quản trị, không có checkpoint. Activation CURRENT_ASSESSED, pre-dispatch PASS 7/7. Bằng chứng nguồn nghiệp vụ dùng chỉ đọc tại Manifest/. Bước tiếp theo là sửa các lỗi có căn cứ và trả bộ kiểm source cho review.

Project dùng chuẩn phát triển của Core đã pin, SHA-256 391619dd9877acd57baa95d60ee4c8b2a4bfe9dcc79211cefb522e273a18338d. MC51 đối chiếu số lượng theo cỡ từ tổng EMPTY với MARKS cùng B/L. MC52 loại đúng nhãn giao nhận và nối trọng lượng khi cùng B/L, khớp số lượng và tổng. MC54 giữ mẫu 16 cột và dữ liệu khai báo, làm nổi cảnh báo chưa xác nhận trong Excel, chỉnh tiêu đề và chân cửa sổ. Báo riêng phần nguồn còn xung đột. Workspace doctor 28/29 ghi BEHIND_PUBLIC_REMOTE, nhưng lịch sử không phân kỳ, bản Core sạch và khớp pin, đủ khả năng chạy và nằm trong origin/main. Kết luận làm mới workspace tách khỏi kích hoạt CORE_ONLY đã đạt của project. Không cập nhật Core hoặc pin trong lần sửa này.

Lượt kiểm tập trung đầu chạy 112 ca trong 11,6 giây, lỗi ở hai nhánh của ca màu Excel: `ValueError: Còn 1 lỗi cần xử lý trước khi xuất file nhập Cảng. Có thể lưu bản đối chiếu JSON.` Probe 1,5 giây xác nhận mẫu tổng hợp gắn tiêu đề COC LADEN cho cả dòng RF EMPTY, phát sinh VIMC_STATUS_SCOPE_CONFLICT đúng quy tắc trước khi tạo Excel. Sửa fixture để kiểm màu trên nhóm không có tiêu đề xung đột. Không nới chốt dữ liệu. Ba manifest thật đã tái hiện kết quả mới 138/0/0, 490/1/6 và 317/0/18 theo thứ tự dòng/lỗi/cảnh báo.

Lượt tập trung tiếp theo 112 ca, 12,4 giây, còn hai sai lệch trong phép đo màu: `AssertionError: '' is not None` do XlsxWriter giữ chuỗi trống, và `AssertionError: Tuples differ: ('A2:P4', 'A3:P3') != ('A3:P3', 'A2:P4')` do Excel lưu vùng theo vị trí, còn thứ tự áp dụng nằm trong priority. Trace xác nhận màu, cột seal và trọng lượng ở nhánh trước đều qua kiểm. Sửa phép kiểm đọc priority và nhận đúng giá trị trống. Không có sai lệch của luồng đọc ba manifest ở hai lượt này.

Probe hồi quy năm file cũ ban đầu gặp AssertionError vì chưa chọn sheet MANIFEST ở ba workbook VINAFCO nhiều bảng. Probe xác nhận VINAFCO_MULTIPLE_TABLES đúng hành vi khi để tự chọn. Lặp lại theo cùng cấu hình lần trước đạt 788/0/3. Excel COM trả 0x800A03EC khi mở file màu mẫu, kể cả khi thử bản sao ở thư mục tạm. Kết quả màu xác minh từ rules OOXML và số thứ tự của dòng cảnh báo.

Bàn giao nguồn tại HEAD a74c224 với test phát hành PASS 290 ca và 137 SHA-256. Bảng ba cặp workbook, các ô trọng yếu và giới hạn ở docs/reviews/LEGACY_COMPAT_REVIEW.md. Replay và log trong .cvf/runtime/manifest-nov25. SHA-256 sáu workbook của người dùng đều giữ nguyên. Giao diện Tk có tiêu đề Manifest Cleaner 1.2.7 và chân cửa sổ Tien - Tan Thuan Port @2026, đo ở 100%, 125% và 150%. Chưa commit hay build EXE. Xung đột kích cỡ BDNA tại L699/S699 cần xác nhận trước khi xuất.

### Phản hồi nghiệp vụ về reefer, tank và vị trí tác giả

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER, MC51/MC52/MC54 theo WO_MC_LEGACY_COMPAT.md. Project REVIEW, Core pin b6d5a51a1e90c1c03426baa3d355834089ac652a, CORE_ONLY, CURRENT_ASSESSED, pre-dispatch PASS 7/7, trần R2, live evidence YES cho tuyên bố quản trị, không có checkpoint. Cùng working tree a74c224 và handoff active. Operator xác nhận dòng 40HC có MARKS 40RF và mô tả lạnh là reefer cao có hàng, được xuất kèm cảnh báo. Sửa rule có điều kiện, dùng thông số reefer theo hãng khai thác cho ngưỡng cảnh báo rỗng, rồi kiểm Excel và giao diện. Đặt tác giả giữa hàng chọn hãng khi đủ chỗ. Core và dữ liệu đầu vào dùng chỉ đọc.

Lượt kiểm tập trung 116 ca, 16,0 giây. Ở 150%, nhận `AssertionError: 1 != 0` cho vị trí tác giả và `AssertionError: 0 is not true : .!notebook.!frame2.!frame2.!frame.!frame2.!text` cho vùng chi tiết. Probe 2,7 giây đo màn hình Tk 1536 × 960 và tổng ba nhóm trên thanh 1629 px chưa tính padding. Dòng bổ sung dưới thanh làm panel chỉ còn 91 px ở minsize. Điều chỉnh tác giả vào hàng chân trang hiện có khi thiếu chỗ, giữ chiều cao thanh và kiểm cả hai vị trí.

Probe Tk sau reflow 2,9 giây, ca minsize qua cả ba tỷ lệ. Phép so vị trí trả `AssertionError: <tkinter.ttk.Frame object .!frame> != '.!frame'` ở thanh hãng và cùng lỗi kiểu ở chân trang. Trace cho thấy `place_info()['in']` trả đối tượng ttk.Frame đúng, test đang so chuỗi. Chuyển cả hai phía sang tên widget Tcl. Replay ba file thật cùng xuất Excel/mở lại JSON đều đạt 490/0/7, 138/0/0 và 317/0/3.

Bàn giao sửa reefer tại HEAD a74c224. Full release PASS 294 test và 137 mục SHA-256. Các phép kiểm Tk qua 100/125/150%, xác minh tác giả căn giữa khoảng trên cùng khi đủ rộng và chân trang khi quá hẹp. Replay xác nhận cả ba manifest xuất Excel 16 cột, đúng tập cảnh báo tô vàng, mở lại JSON và giữ SHA-256 cả sáu file nguồn. Năm manifest hồi quy 788/0/3. Quy tắc nguồn và tham chiếu Hapag-Lloyd, BIC, Seaco trong hồ sơ LEGACY_COMPAT_REVIEW. Bằng chứng cục bộ tại .cvf/runtime/reefer-nov25. Chưa commit và chưa build EXE.

Kiểm ảnh đã chụp cả hai bố cục trong 1,4 giây. Ở minsize 125%, dòng tác giả căn giữa đúng nhưng nút Cấu hình đọc sát mép và bị cắt viền. Theo số đo Tk, hai nhóm nút cần 1171 px, trong khi client 1175 px còn phải dành padding hai bên. Tăng chiều rộng tối thiểu vừa đủ và đưa cả hai nút phải vào phép kiểm bounds.

### Căn giữa tên tác giả ở chân cửa sổ

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER theo MC54, project REVIEW, Core b6d5a51a1e90c1c03426baa3d355834089ac652a, CURRENT_ASSESSED, pre-dispatch PASS 7/7. Trần R2, lượt sửa Tk R1, live evidence YES cho tuyên bố quản trị, không có checkpoint. Operator làm rõ tên tác giả luôn nằm giữa chân cửa sổ. Kiểm vị trí ở các độ rộng và DPI, cập nhật hồ sơ, chạy gate bàn giao.

Dòng tác giả là widget của chân cửa sổ, luôn căn theo trục giữa và ngang với tùy chọn JSON. Kiểm Tk thật ở 100%, 125% và 150% tại chiều rộng tối thiểu và chiều rộng thường. Check release PASS 294 test và 137 mục SHA-256. Bằng chứng cục bộ trong .cvf/runtime/author-footer. Chưa commit hoặc build EXE.

### Bỏ dòng nhắc lặp ở chân cửa sổ

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER theo MC54, project REVIEW, Core b6d5a51a1e90c1c03426baa3d355834089ac652a, CURRENT_ASSESSED, pre-dispatch PASS 7/7. Trần R2, lượt chỉnh hiển thị R1, live evidence YES cho tuyên bố quản trị, không có checkpoint. Operator yêu cầu bỏ dòng nhắc ban đầu và dòng tóm tắt đọc xong ở chân cửa sổ. Bước tiếp theo sửa bản hiển thị, kiểm hồi quy và chạy gate bàn giao.

Tk thật với workbook tổng hợp xác nhận chân cửa sổ trống khi mở app và khi đọc xong file có cảnh báo; dải số đếm và tab Cần kiểm tra vẫn có cảnh báo. Kiểm trạng thái đang đọc, lỗi đọc và xuất thành công. Check release PASS 294 test, 137 mục SHA-256. Ảnh và log trong .cvf/runtime/footer-copy. Chưa commit hay build EXE.

### Trình bày trọng lượng và đối chiếu mã trong Excel

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER, MC54 theo WO_MC_LEGACY_COMPAT.md, project REVIEW, Core b6d5a51a1e90c1c03426baa3d355834089ac652a, CURRENT_ASSESSED, pre-dispatch PASS 7/7. Trần R2 do kiểm workbook thật cục bộ, live evidence YES cho tuyên bố quản trị, không có checkpoint. Operator yêu cầu số nguyên hiện không có dấu chấm và ghi chú, màu cho mã cần đối chiếu. Dùng định dạng General của Excel VOSCO cũ, các mẫu tô màu seal theo hãng và các cảnh báo mã container đang hiệu lực. Đối chiếu seal là tham chiếu trình bày, giữ nguyên giá trị xuất và điều kiện chặn.

Bàn giao Excel General và tô ô định danh theo STT để đi cùng dòng khi sắp xếp. Xác nhận riêng trường seal sẽ bỏ dấu tham chiếu khi xuất. VFON 317 dòng, 0 lỗi chặn, 3 cảnh báo phiên, 96 dòng seal trùng bản cũ, hai cột seal nguyên giá trị đối chứng. Check release PASS 296 test và 137 SHA-256. Đọc ba workbook liên quan cục bộ và kiểm SHA-256 trước/sau. Ảnh gốc, workbook và EXE không bị thay đổi. Log cùng chứng cứ tại .cvf/runtime/export-reference. Chưa commit hay build EXE.

### README theo quy trình và lần push đầu lên GitHub

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER theo MC54. Project REVIEW, Core b6d5a51a1e90c1c03426baa3d355834089ac652a, activation CURRENT_ASSESSED, pre-dispatch PASS 7/7, trần R2, live evidence YES cho tuyên bố quản trị, không có checkpoint. Operator yêu cầu viết README theo quy trình và push repo đích đã nêu. Repo GitHub công khai, chưa có ref. Phạm vi bàn giao gồm mã nguồn và kiểm thử đã làm trong working tree cùng README. Bước tiếp theo kiểm source kit, các tệp đã theo dõi và lịch sử trước khi chuyển COMMIT_STEWARD.

COMMIT_STEWARD theo yêu cầu push của operator, project tiếp tục REVIEW. README 40 dòng theo luồng Windows, đối chiếu và xuất. Đã kiểm lệnh CLI bằng mẫu tổng hợp, check release PASS 296 test và 137 mục SHA-256, worker-return PASS 7/7. Lịch sử chỉ theo dõi workbook mẫu và fixture; rà 309 blob văn bản theo mẫu token, khóa và số giấy tờ không phát hiện ứng viên. .gitignore bỏ qua Manifest/ có dữ liệu thật. Bước tiếp theo stage đúng tập tệp mã nguồn, tài liệu và test, chạy pre-commit rồi push main tới GitHub.

### Tinh chỉnh giao diện và tách cont 20'/40' ở thẻ số liệu

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER theo MC54 trong WO_MC_LEGACY_COMPAT.md, project REVIEW, Core ../.Controlled-Vibe-Framework-CVF tại b6d5a51a1e90c1c03426baa3d355834089ac652a, CORE_ONLY, activation CURRENT_ASSESSED ngày 25-11-2026. Trần R2, lượt chỉnh hiển thị Tk R1, live evidence YES cho tuyên bố quản trị, không có checkpoint. Bàn giao active là file này, bước tiếp theo của project giữ nguyên.

Operator xem hai ảnh mô phỏng dữ liệu tổng hợp ngày 25-11-2026 và chọn hướng A (tinh chỉnh theme `clam`), kèm thanh cuộn mảnh nếu chi phí thấp, không thêm thư viện `sv-ttk`. Operator yêu cầu thêm số cont 20'/40' trên thẻ số liệu, ví dụ "F · Có hàng: 82/200". Phạm vi gồm màu, viền, thẻ số liệu, sọc dòng, ký hiệu trạng thái, checkbox, thanh cuộn, ô JSON đặt cạnh nút Xuất và phần đếm theo cỡ chỉ dùng trên giao diện. Không đổi engine, exporter, JSON hay 16 cột. Giữ quyết định cũ: tên tác giả căn giữa chân cửa sổ và thanh tiến độ luôn giữ chỗ. Cỡ xác định từ mã VTOS: bắt đầu bằng 2 là 20', 40/42 là 40', 45 hoặc L5 là 45' và ghi riêng, không gộp vào 40'.

Bàn giao trên working tree HEAD 8f29120. Check release PASS 299 test và 137 mục SHA-256. Pre-dispatch và worker-return chạy từ Core đã pin, đều đạt. Test Tk đạt ở 100%, 125% và 150% tại kích thước nhỏ nhất. Đối chiếu VFON đọc cục bộ: F 129/153, E 3/31 cộng 1 cont 45', Container 317. SHA-256 ba manifest gốc không đổi. Ảnh mẫu tổng hợp, log và biên nhận gate ở .cvf/runtime/ui-polish. Kết quả và giới hạn ghi tại docs/reviews/ui-1.2.7/README.md. Chưa commit, chưa build EXE, chưa đổi số phiên bản. Cần reviewer độc lập nếu operator muốn tách vai.

Phản hồi operator sau khi dùng thử, cùng MC54, R1, chỉ đổi phần hiển thị. Thẻ F/E ghi theo thứ tự 20'/40'/45' khi có 45'. Bỏ dòng lý do khóa Xuất. Trạng thái và thanh tiến độ chuyển lên cùng dòng với tên file. Chi tiết ở docs/reviews/ui-1.2.7/README.md.

### Commit và build bản giao diện 25-11-2026

Ghi nhận cập nhật, không thay các mục trước. Các câu "chưa commit, chưa build EXE" ở trên áp dụng đến trước thời điểm này.

- Commit `3a065f3` trên `main`, nội dung tinh chỉnh giao diện và số cont 20'/40'/45', 8 file. Pre-commit đạt. Đã push lên `https://github.com/CVF-Ecosystem/Manifest_Cleaner.git`, fast-forward từ `8f29120`. Repo này do operator chỉ định, remote trước đó chưa được cấu hình.
- EXE dựng từ `3a065f3` vào `dist/1.2.7-3a065f3/ManifestCleaner/ManifestCleaner.exe`, SHA-256 `5a626edf2b5fdb2c18e43afde5dd018a168ad1b9c4e3b619d1fc286ca8bed1ba`, PyInstaller 6.22.3, Python 3.11.9. Giữ nguyên `dist/1.2.7` và `dist/ManifestCleaner` (bản 1.2.0 cũ). Số phiên bản trong app vẫn là 1.2.7. Mở thử 12 giây, tiêu đề đúng, không thoát bất thường.
- Chưa có reviewer độc lập cho lượt này. Chưa thử trên máy Cảng. Nghiệm thu nhập Cảng của M32 vẫn mở.
- Trạng thái tiếp theo không đổi: REVIEW, ORCHESTRATOR. Quyết định cần operator: giữ số 1.2.7 hay đổi sang số mới trước khi phát hành.

### Danh sách Gần đây

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER theo MC54 trong WO_MC_LEGACY_COMPAT.md, project REVIEW, Core b6d5a51a1e90c1c03426baa3d355834089ac652a, CORE_ONLY, CURRENT_ASSESSED. Trần R2, lượt chỉnh hiển thị Tk R1, live evidence YES cho tuyên bố quản trị, không có checkpoint. Working tree sạch tại dce9320 trước lượt này. Operator hỏi và chọn thêm danh sách Gần đây: 5 mục, mọi hãng, đặt trong vùng bảng trống.

Mỗi mục lưu cả hãng nên bấm vào dùng đúng quy tắc hãng đó. Dữ liệu ở `recent_files.json` riêng vì `load_settings` từ chối khóa không phải tên hãng, và file này nằm trong .gitignore. Lượt kiểm tập trung đầu có hai lỗi test và một lỗi thật: hàm đọc crash với `{"items": 5}`. Đã sửa. Hai lỗi test là dùng chung file giữa các lần chạy và bấm mục thì đọc thật file rác. Chi tiết ở docs/reviews/ui-1.2.7/README.md. Chưa commit, chưa build EXE, chưa có reviewer độc lập.

### Thẻ SOC/COC và xem trước file

Cùng khai báo MC54, R1, project REVIEW, CURRENT_ASSESSED. Operator chọn thẻ thứ 7 SOC/COC đếm theo dòng và cửa sổ xem trước 16 cột. SOC/COC đọc từ mã hãng khai thác của từng hãng. Bản xem trước gọi `preview_port_rows`, chung hàm dựng dòng với lệnh xuất. Test chứng minh khớp từng ô với Excel của ba mẫu tổng hợp. Chiều rộng tối thiểu 975 thành 995 px logic. Chi tiết và các lỗi đã sửa trong lúc kiểm ở docs/reviews/ui-1.2.7/README.md. Danh sách Gần đây, SOC/COC và xem trước cùng nằm trong working tree sau dce9320, chưa commit, chưa build EXE, chưa có reviewer độc lập.

### Commit và build c201da1

Ghi nhận cập nhật, không thay các mục trước. Các câu "chưa commit, chưa build EXE" ở trên áp dụng đến trước thời điểm này.

- Commit `c201da1` trên `main`: danh sách Gần đây (5 mục, mọi hãng, lưu trong `recent_files.json`, đã git-ignore), thẻ SOC/COC đếm theo dòng và cửa sổ Xem trước 16 cột dùng chung hàm dựng dòng với lệnh xuất. Chiều rộng tối thiểu 995 px logic. Pre-commit đạt. Đã push fast-forward từ `dce9320` lên `https://github.com/CVF-Ecosystem/Manifest_Cleaner.git`; remote `main` hiện là `c201da1`.
- EXE dựng từ `c201da1` vào `dist/1.2.7-c201da1/ManifestCleaner/ManifestCleaner.exe`, SHA-256 `5842e8da7a1efcb0d4f19326ca17ba0aefdf0857b8e95416105f1f7bdf1d5289`. Mở thử 12 giây, tiêu đề đúng, không thoát bất thường. Giữ nguyên các bản build trước.
- Kiểm phát hành trước commit: 311 test, 137 checksum, gate worker-return đạt. Ba manifest gốc trong `Manifest/` không đổi SHA-256.
- Chưa có reviewer độc lập cho lượt này. Chưa thử trên máy Cảng. Số phiên bản vẫn là 1.2.7. Nghiệm thu nhập Cảng của M32 vẫn mở.
- Trạng thái không đổi: REVIEW, ORCHESTRATOR. Quyết định cần operator: giữ số 1.2.7 hay đổi sang số mới trước khi phát hành.

### Nút phóng to cho cửa sổ phụ

Cùng khai báo MC54, R1, project REVIEW, CURRENT_ASSESSED. Working tree sạch tại ec770bb trước lượt này. Operator đồng ý thêm nút phóng to/khôi phục cho sáu cửa sổ phụ, không thêm thu nhỏ vì cửa sổ phụ khóa cửa sổ chính. Chi tiết ở docs/reviews/ui-1.2.7/README.md. Chưa commit, chưa build EXE, chưa có reviewer độc lập.

### Bản một file cho người dùng cuối

Cùng khai báo MC54, R1, project REVIEW, CURRENT_ASSESSED. Working tree sạch tại 7c22793 trước lượt này. Operator xóa chủ ý các thư mục dist cũ và các bản 1.2.7-<mã commit>; handoff và hồ sơ review còn ghi các đường dẫn đó cùng SHA-256, nhưng file không còn, và build lại không bảo đảm ra đúng mã băm. Operator chọn: bản zip của thư mục chỉ dùng cho máy operator và vài người được chọn; người dùng cuối nhận đúng một file exe.

Thêm `ManifestCleaner-onefile.spec` (cùng khối Analysis với `ManifestCleaner.spec`, EXE gói cả binaries và datas), `BUILD_ONEFILE.cmd` (cùng các bước với BUILD_EXE.cmd, ra `dist\onefile\ManifestCleaner.exe`, không đụng `dist\ManifestCleaner`) và `tests/test_packaging_onefile.py` với bốn test: hai spec không lệch nhau, spec một file không dùng COLLECT, script build ghi riêng và giữ CRLF, và không đọc `sys._MEIPASS` cho dữ liệu người dùng. Không đổi mã ứng dụng: `sys.executable` là đường dẫn exe thật, đã kiểm bằng một exe mẫu chạy từ đường dẫn có dấu và khoảng trắng, nên `settings.json` và `recent_files.json` vẫn nằm cạnh exe.

Đã chạy chính `BUILD_ONEFILE.cmd` (test, PyInstaller 6.22.3, BUILD_INFO) trong 102 giây. File 35,98 MB so với khoảng 86 MB của bản thư mục. SHA-256 A643481321C36460BB8B6BB06F2D2F1EF927D781D6BDBB0C90BF8A6A1879BE41, dựng từ working tree tại 7c22793 cộng các file mới, chưa commit. Danh sách module trong file khớp bản thư mục, gồm ba adapter, gui, exporter, xlrd, xlsxwriter, openpyxl. Mở thử từ đường dẫn có dấu tiếng Việt ba lần: cửa sổ hiện sau 6,65 đến 7,17 giây, bản thư mục là 0,56 giây. Đóng bình thường không để lại thư mục `_MEI` trong `%TEMP%`. Tắt cưỡng bức thì để lại, khoảng 74 MB mỗi lần; các thư mục do phép đo của tôi tạo ra đã được xóa.

Chưa kiểm: mở manifest thật và xuất Excel bằng bản một file, chạy trên máy chưa cài Python, phần mềm diệt virus hay chính sách chặn chạy từ `%TEMP%` của Cảng. Các mục đó nằm ở mục F của docs/WINDOWS_RELEASE_CHECKLIST.md. Một file exe không phải biện pháp bảo vệ bản quyền, vì mã Python đóng gói vẫn trích ra được. Quyết định còn mở cho operator: thông báo bản quyền trong thuộc tính file exe, và màn hình chờ khi mở. Chưa commit, chưa có reviewer độc lập.

### Màn hình chờ cho bản một file

Operator đồng ý thêm màn hình chờ và yêu cầu commit rồi push. Chỉ bản một file có màn hình chờ, vì bản thư mục mở trong khoảng nửa giây. Ảnh `assets/splash.png` (560 x 180, có sẵn chữ vì chữ phải hiện trước khi Python chạy) do `scripts/make_splash.py` vẽ bằng Tkinter và chụp bằng GDI, không thêm thư viện. `ManifestCleaner-onefile.spec` thêm `Splash`, và `gui._close_splash()` đóng nó sau khi dựng cửa sổ chính, trước vòng lặp sự kiện. Từ mã nguồn hoặc bản thư mục thì `pyi_splash` không có nên hàm không làm gì. Thêm ba test: ảnh hợp lệ và chỉ spec một file có Splash; `_close_splash` im lặng khi không có PyInstaller, đóng đúng một lần, và không làm app dừng khi đóng lỗi; `main` đóng màn hình chờ sau khi dựng cửa sổ và trước vòng lặp.

Build lại bằng `BUILD_ONEFILE.cmd` trong 68 giây, file 35,99 MB, SHA-256 0FE5A40D65D9812255529922C9D9CE6DC481951AC735B302BCE5B42F590AC846, dựng từ working tree sau 7c22793 cộng các file mới. Chạy từ đường dẫn có dấu tiếng Việt: màn hình chờ hiện sau 0,66 giây, cửa sổ chính lên sau 6,25 giây, rồi chỉ còn cửa sổ chính. Đóng bình thường không để lại `_MEI` trong `%TEMP%`. Ảnh chụp toàn màn hình dùng để kiểm đã bị xóa vì chứa cả cửa sổ làm việc của operator.

Trong lúc build lại, `dist/onefile/recent_files.json` đã có sẵn, tạo lúc 18:20, trước lần build này. Operator có vẻ đã chạy bản một file trước đó và mở hai manifest VOSCO, nên danh sách Gần đây đã ghi đúng cạnh file exe trong bản một file. Đây chỉ cho biết hai file đọc được và danh sách ghi đúng chỗ, chưa phải kiểm xuất Excel. File này là dữ liệu của operator và được để nguyên.

Chưa kiểm trên máy Cảng, chưa có reviewer độc lập. Quyết định còn mở: thông báo bản quyền trong thuộc tính file exe, cần nguyên văn từ operator.

### VOSCO FF2643S: lỗi import do nhãn DOOR-CY và CY-DOOR

CVF Agent Declaration. Manifest_Cleaner, IMPLEMENTATION_WORKER theo MC52 trong WO_MC_LEGACY_COMPAT.md, project REVIEW, Core ../.Controlled-Vibe-Framework-CVF tại b6d5a51a1e90c1c03426baa3d355834089ac652a, CORE_ONLY. Activation CURRENT_ASSESSED và pre-dispatch PASS 7/7 ngày 26-11-2026. Trần R2 do đọc manifest thật cục bộ, live evidence YES cho tuyên bố quản trị, không có checkpoint. Working tree sạch tại 510526b trước lượt này. Operator báo `Manifest/MNF TAU FF2643S.xls` (VOSCO) lỗi khi import.

Tái hiện: 300 dòng, 21 lỗi chặn, 36 cảnh báo. Nguyên nhân: dòng tiêu đề vận đơn có cột K ghi nhãn giao nhận `DOOR-CY` (K17, K43) và `CY-DOOR` (K879), trong khi danh sách nhãn của VOSCO chỉ có sáu nhãn khác, nên ba nhãn bị đọc thành số container. Ba dòng giả đó kéo theo 30 cảnh báo "chưa rõ phạm vi đếm". Sửa: thêm hai nhãn vào `_DELIVERY_MODE_LABELS` trong `manifest_cleaner/carriers/vosco/adapter.py`, không thêm biến thể chưa quan sát. Chữ lạ cạnh số vận đơn vẫn bị giữ làm ứng viên container để xem lại.

Kết quả: 297 dòng, 88 vận đơn, 0 lỗi chặn, 4 cảnh báo. Khớp 297 container và 88 vận đơn của `Processed_MNF TAU FF2643S.xlsx` do app cũ xuất. Còn bốn container FAJU (EMPTY TANK nặng khoảng 11 tấn) mà app cũ ghi F; app này giữ E theo nguồn, chờ xác nhận. Mười trọng lượng app cũ để trống nay có số, đúng bằng tổng 565,85 của vận đơn VOSHPH268283. Chạy 8 file trong Manifest/ và dist/ với ba hãng (24 tổ hợp): 23 tổ hợp giống hệt trước và sau, chỉ FF2643S với VOSCO đổi. Xuất thử vào thư mục tạm đạt 297 dòng, 16 cột, mở lại JSON đạt. SHA-256 file nguồn không đổi. Thêm hai ca hồi quy và mở rộng một ca; hai ca đầu thất bại với danh sách nhãn cũ. Chi tiết ở docs/reviews/LEGACY_COMPAT_REVIEW.md.

Chưa commit, chưa build lại EXE: các bản EXE hiện có vẫn mang mã cũ nên vẫn gặp lỗi này cho tới khi build lại. Chưa có reviewer độc lập. Bốn cảnh báo EMPTY_WEIGHT_CONFLICT vẫn chờ xác nhận nguồn.

### MC3: mẫu xuất TOS và cửa sổ Đổi B/L (dispatch)

CVF Agent Declaration:

- Project Manifest_Cleaner, Core ../.Controlled-Vibe-Framework-CVF tại b6d5a51a1e90c1c03426baa3d355834089ac652a, CORE_ONLY và PINNED_CORE.
- Phase BUILD. Trần R2, vì file xuất đi thẳng vào TOS của Cảng. Live evidence YES cho mọi tuyên bố quản trị.
- Vai: ORCHESTRATOR chuyển sang IMPLEMENTATION_WORKER.
- Handoff này đang hoạt động. Bước tiếp theo được phép: build MC61–MC63. Không có checkpoint đang treo.

Ngày 26-11-2026, operator đưa mẫu TOS `Manifest/Vtos.xlsx` (46 cột), cùng hai file bill VIMC và bill VOSCO, và chốt bốn điểm:

- Dùng một mẫu xuất chung theo TOS.
- Giữ quy tắc một phiên xử lý một workbook của một hãng. Đổi B/L làm ở một chỗ tách riêng do người dùng tự thực hiện.
- Ghi chú để trống trong Excel và vẫn hiện trên app.
- Trọng lượng theo manifest.

Ghi lại các bước:

- SPEC_AUTHOR viết `docs/roadmaps/MC_TOS_EXPORT.md` (MC61–MC64). WORK_ORDER_AUTHOR viết `docs/work_orders/WO_MC_TOS_EXPORT.md`. Đã đăng ký MC3 trong `docs/milestone-coverage-authority.json`.
- Reviewer độc lập (Claude subagent, Opus 5.5) trả ADMIT_WITH_NOTES, có 8 ghi chú, không ghi chú nào chặn. Orchestrator đã đưa cả 8 ghi chú vào roadmap và work order trước khi gắn vào hồ sơ kích hoạt. Phần sửa này chưa được review lại.
- Pre-dispatch trusted: bản chẩn đoán FAIL ACT-01 vì chưa gắn work order. Sau khi gắn vào `.cvf/workspace-activation.json`, gate đạt PASS 7/7. Bằng chứng ở `docs/reviews/activation-tos/`. Activation CURRENT_ASSESSED.
- Base là `510526b`. Thay đổi MC52 (DOOR-CY/CY-DOOR) chưa commit vẫn để riêng như work order ghi.
- Material-SHA marker: pending.

### MC3: kết quả BUILD

Vai chuyển từ IMPLEMENTATION_WORKER về ORCHESTRATOR. Project chuyển sang phase REVIEW. Chi tiết và bằng chứng ở `docs/reviews/MC3_TOS_EXPORT_REVIEW.md`.

- **MC61.** Một mẫu xuất cho cả ba hãng: 46 tiêu đề TOS, sheet `Sheet1`. Ghi chú và STT chỉ hiện trên app. Kích cỡ là mã VTOS. ISO và mã loại hàng chỉ điền theo cặp đã thấy trong mẫu TOS. Màu ô cố định thay cho định dạng có điều kiện.
- **MC62.** `manifest_cleaner/bl_change.py` và tab thứ ba **Đổi B/L**.
  - Tab đặt cạnh Container và Cần kiểm tra. Không dùng nút trên thanh công cụ, vì nút đó làm thanh vượt chiều rộng tối thiểu ở 150%. Lần thử nâng chiều rộng tối thiểu lên 1080 px đã được trả lại 995 px.
- **MC63.**
  - 329 test đạt, gồm 7 ca mới. Phiên review v2 của bản 1.1.0 mở lại được.
  - Đối chiếu cục bộ FF2643S cộng bill VIMC: khớp Vtos.xlsx trên 297/297 container, trừ 8 cont 40RH rỗng theo manifest.
  - Gate worker-return PASS 7/7. Kiểm tra phát hành PASS, 151 mục SHA-256. Catalog PASS.
- **Tài liệu.** Đã sửa dòng quy tắc 16 cột trong `AGENTS.md`, cùng AUDIT_FIXES, UI_DESIGN_DECISIONS, README, ADAPTER_CONTRACT, DEVELOPER_HANDOFF và GUI_V110. Bộ `samples/` được tạo lại. Golden fixture được chép sang mẫu TOS theo quy tắc ghi trong fixture.

Chưa có review độc lập cho phần triển khai. Chưa commit, chưa build EXE. MC52 vẫn chưa commit. Còn mở: MC64 (operator import thử trên TOS, kiểm 13 cột để trống) và mã ISO/loại hàng chưa có bằng chứng.

### MC3: tự review

Operator yêu cầu đổi vai. ORCHESTRATOR chuyển sang REVIEWER, chính là agent đã triển khai, nên đây là tự review, không phải review độc lập. Chi tiết ở `docs/reviews/MC3_TOS_EXPORT_REVIEW.md`, mục "Tự review của agent triển khai".

Reviewer sửa ngay ba lỗi:

- Tab Đổi B/L che mất nút Xuất ở kích thước tối thiểu. Đã đổi bố cục và thêm test.
- Thông báo sau khi xuất, `START_HERE.html` và checklist phát hành còn ghi 16 cột.
- Hai cột Loại hàng hiện cùng tên trên app.

Bốn điểm chỉ ghi nhận, không sửa. Sau sửa: 330 test đạt, đối chiếu cục bộ không đổi, gate worker-return và reviewer-fast PASS. Reviewer-fast đạt vì hồ sơ không khai báo vai reviewer, nên chưa chứng minh tính độc lập.

Vai chuyển về ORCHESTRATOR. Work order vẫn yêu cầu review độc lập cho phần triển khai trước khi commit.

### MC3: quyết định commit

Ngày 26-11-2026, operator yêu cầu commit sau khi đọc kết quả tự review. Operator không chọn mở reviewer độc lập cho phần triển khai. Vì vậy MC3 được commit trên cơ sở tự review đã công bố. Đây là quyết định của operator, không phải review độc lập. Yêu cầu reviewer độc lập ở mức R2 vẫn chưa được đáp ứng và được ghi là còn mở.

COMMIT_STEWARD chia làm hai commit cục bộ trên `main`, không push:

1. MC52 (DOOR-CY/CY-DOOR) là `b8f1c50`. Chạy riêng trong worktree tạm: 322 test đạt, kiểm tra phát hành PASS.
2. MC3 là `8c1f5bf`. Trước khi commit: 330 test đạt, kiểm tra phát hành PASS với 151 mục, catalog PASS, gate pre-commit PASS 7/7, activation CURRENT_ASSESSED.

Commit continuity này ghi lại hai mã commit trên. Chưa push lên remote, chưa build EXE. Bước tiếp theo:

- Operator import thử file mẫu TOS trên TOS (MC64).
- Quyết định có push và build lại EXE hay không.
- Reviewer độc lập cho MC3 nếu operator muốn.

### MC3: thử với manifest VIMC gốc và quyết định về cont VINAFCO

Ngày 26-11-2026 đã thử với manifest VIMC gốc `MNF FF2643S_VIMC.xls`, chỉ ghi vào thư mục tạm:

- Bước một: 36 container, 18 B/L, 0 lỗi, 0 cảnh báo.
- Đổi B/L với file tàu `..._VOSCO_CLEAN_new.xlsx`: 36 container đổi, 0 khác biệt.
- So với Vtos.xlsx trên 297 container: khớp, trừ 8 cont 40RH rỗng đã chốt và 1 container. Container đó là VFCU2251345: app ghi SVM theo quy tắc VIMC, TOS ghi VFC.
- Trong phiên VIMC, sửa tay thành VFC bị chặn bởi lỗi UNKNOWN_OPERATOR.

Quyết định của operator:

- Giữ nguyên quy tắc VIMC.
- Trước mắt sửa tay ô Hãng khai thác trong file Excel cuối.
- Về lâu dài, VINAFCO sẽ gửi manifest riêng. File đó đi qua bước một với quy tắc VINAFCO, rồi qua tab Đổi B/L lần thứ hai.

Đã kiểm việc chạy hai lần nối tiếp: file kết quả đọc lại được làm file tàu. Chạy lại cùng một file VIMC thì không có thay đổi nào. Chạy với một file VINAFCO tổng hợp thì đổi SVM thành VFC.

Còn mở: chưa có manifest VINAFCO thật cho hàng đi tàu hãng khác, nên chưa biết bộ đọc VINAFCO có đọc đúng bố cục đó không.

### MC62: hướng dẫn cho quy trình Đổi B/L

Operator nhận xét: quy trình Đổi B/L khó hiểu nhất với người dùng. Lượt này giữ cùng phạm vi MC62 và WO_MC_TOS_EXPORT, không đổi quy tắc dữ liệu. Những gì đã thêm:

- Trong tab: một dòng tóm tắt B1, B2, B3 và nút **Hướng dẫn…** mở bản đầy đủ. Bản đầy đủ có phần chạy nối tiếp cho hãng thứ ba và phần sửa tay VFC.
- Nhãn hai ô chọn file: "File tàu (B1)" và "File hãng gửi hàng (B2)".
- Hộp chọn file hiện cả .xls. Khi người dùng chọn manifest gốc hoặc file theo mẫu cũ, app nhắc làm B1 hoặc B2 trước. Lời nhắc dùng `bl_change.NotExportedError`.
- Mục 6 của Hướng dẫn nhanh và README mục "Hàng của hãng khác đi trên tàu" ghi cùng quy trình. README bỏ câu "Excel ghi chú".

Một lệnh sửa trung gian đã chèn dấu xuống dòng thật vào chuỗi Python. Lỗi được phát hiện khi import thất bại và được sửa trước khi chạy test.

Kết quả: 331 test đạt, gồm ca mới cho việc chọn manifest gốc và nút Hướng dẫn. Ca kích thước tối thiểu vẫn đạt sau khi thêm dòng tóm tắt. Chưa commit.

### MC3: commit hướng dẫn, push và build EXE

Operator yêu cầu commit, push GitHub và build EXE ngày 26-11-2026.

- Commit `3ded484` (hướng dẫn B1, B2, B3 và lời nhắc chọn nhầm manifest gốc). Gate pre-commit PASS 7/7.
- Push fast-forward `510526b..3ded484` lên `https://github.com/CVF-Ecosystem/Manifest_Cleaner.git`. Remote `main` và local cùng là `3ded484`. Gồm cả `b8f1c50`, `8c1f5bf` và `1225afe`.
- Build bằng `BUILD_EXE.cmd` và `BUILD_ONEFILE.cmd`. Mỗi lần chạy 331 test đạt rồi mới đóng gói.
  - `dist/ManifestCleaner/ManifestCleaner.exe`, SHA-256 `6faa930a4033d20288f20883802ada357a64bc5b272e45f5bf97672cc94c4649`.
  - `dist/onefile/ManifestCleaner.exe`, SHA-256 `f8ef6decb26f8f23eb51500775f777be4b89f9db2c0b5cd1661ed9ed5bad20da`.
  - Cả hai chứa `manifest_cleaner.bl_change`. Cả hai mở cửa sổ "Manifest Cleaner 1.2.7" (bản thư mục sau 8,6 giây, bản một file sau 5,1 giây) và đóng bình thường, không còn tiến trình hay thư mục `_MEI`.
- Lần chạy build đầu thất bại ngay vì `cmd` không tìm thấy script theo tên trần. Không có gì bị đổi. Đã chạy lại bằng đường dẫn đầy đủ.
- Build bản thư mục xóa `dist/ManifestCleaner/recent_files.json` của operator. File được sao lưu trước và trả lại, giống hệt. `dist/onefile/recent_files.json` không đổi.

Chưa làm: chạy EXE với manifest thật, xuất Excel hoặc dùng tab Đổi B/L; chạy trên máy Cảng. Số phiên bản vẫn là 1.2.7. Mã băm EXE không tái lập được giữa các lần build. MC64 (operator import thử trên TOS) và review độc lập cho MC3 vẫn mở.

### MC64: kết quả import thử trên TOS

Ngày 26-11-2026, operator đưa `Manifest/Test/Template_LuocKhaiHangHoa.xlsx` (mẫu TOS dùng để import thật) và `Manifest/Test/mnf.xlsx` (file ghép thủ công đã import được vào TOS). 14 cột app điền trong `mnf.xlsx` khớp file `_DOI_BL.xlsx` của app trên 297 container. Operator chốt: bỏ qua cột Xác nhận, giữ nguyên mẫu xuất, chỉ nạp dữ liệu đã xử lý vào đúng cột. Chi tiết ở `docs/reviews/MC3_TOS_EXPORT_REVIEW.md`, mục "Kết quả import thử trên TOS". Không đổi mã.

Còn mở:

- Hai dòng đầu của `mnf.xlsx` còn giá trị OOG và Cảng chuyển/giao nhận của mẫu. Cần operator kiểm TOS.
- 7 cột operator điền tay thay đổi theo tàu. Chưa quyết định có đưa vào app hay không.
- Mã Hàng nội/ngoại `F` đi với `Hàng nội` chưa khớp Vtos.xlsx (`L` với `Hàng nội`).
- Cont VINAFCO còn SVM, chưa được sửa tay thành VFC.
- Review độc lập cho MC3 chưa có. Chưa commit lượt ghi chép này.

### MC64 sửa theo mẫu TOS thật: giao việc

CVF Agent Declaration:

- Project Manifest_Cleaner, Core b6d5a51a, CORE_ONLY. Activation CURRENT_ASSESSED, pre-dispatch PASS 7/7.
- Phase REVIEW, chuyển sang sửa lỗi cùng phạm vi. Trần R2. Live evidence YES cho mọi tuyên bố quản trị.
- Không có checkpoint đang treo.

Phân vai do operator chốt ngày 26-11-2026: agent này là ORCHESTRATOR và REVIEWER. Agent làm việc được gọi là Sonnet 5.5, effort high, giữ vai IMPLEMENTATION_WORKER cho việc khó. Haiku 5.5, effort high, nhận các việc dễ. Như vậy reviewer tách khỏi người làm cho lượt này.

Căn cứ: Template TOS thật và `mnf.xlsx` đã import được. Operator yêu cầu app ghi dữ liệu đã lọc thẳng vào cấu trúc Template, thay cho copy/paste. Các cột app không có dữ liệu để trống.

Đánh giá phạm vi:

- Mục tiêu không đổi: file import được vào TOS, theo MC61 và MC64.
- Đường dẫn cũng không đổi: `manifest_cleaner/`, `tests/`, tài liệu.
- Rủi ro, tác động ngoài và người commit giữ nguyên.
- Vì vậy đây là sửa lỗi cùng phạm vi WO_MC_TOS_EXPORT, không cần work order mới.

Thay đổi:

- Xuất thành Excel Table `Sheet1`, kiểu TableStyleMedium2, 47 cột: 46 cột TOS cộng `Column1`.
- Tab Đổi B/L nhận cả file 46 cột lẫn file 47 cột.

Base `b62c509`. Material-SHA marker: pending.

### MC64 sửa theo mẫu TOS thật: kết quả và review

- Worker Sonnet 5.5 (effort high) làm xong trong `manifest_cleaner/` và `tests/`. Lượt này không commit.
- Reviewer là Opus 5.5 orchestrator, không viết mã của lượt này. Hồ sơ ở `docs/reviews/MC64_TOS_TEMPLATE_REVIEW.md`.
- Kết quả: 342 test đạt, gate worker-return PASS 7/7, reviewer-fast PASS 8/8, kiểm tra phát hành PASS với 152 mục.
- Chạy luồng FF2643S thật cho ra file giống `mnf.xlsx` về cấu trúc Table và các cột app điền, trên 297/297 container.
- Reviewer tự sửa chữ trên app và tài liệu sang "mẫu import TOS (Template_LuocKhaiHangHoa)". Dòng quy tắc trong `AGENTS.md` đổi cùng nội dung.
- Không kiểm được bằng Excel thật: COM báo `0x800A03EC` cả với `mnf.xlsx`, tức là lỗi do môi trường.
- File thử cho operator: `Manifest/Test/FF2643S_APP_TEMPLATE_DOI_BL.xlsx`. Chưa commit, chưa build EXE.

### MC64: TOS nhận file của app; điền sẵn các cột cố định

Ngày 26-11-2026, operator báo `Manifest/Test/FF2643S_APP_TEMPLATE_DOI_BL.xlsx`, tức file app xuất theo Template, **đã import vào SGPTOS thành công**. Ảnh Lược khai hàng hóa cho thấy dữ liệu nạp đúng cột.

Operator quyết định điền sẵn cho tàu nội địa, ở mọi dòng của cả ba hãng, viết hoa toàn bộ:

| Cột | Giá trị |
|---|---|
| R "Phương Án" | `NTAU` |
| S "Phương Án " | `NHẬP TÀU` |
| T "Phương Thức Giao Nhận" | `TAU-BAI` |
| U "Phương Thức Giao Nhận " | `GIAO NHẬN TÀU <=> BÃI` |
| AF "CntrClass" | `IMPORT` |
| AG "Hàng nội/ngoại" | để trống |
| AH "Hàng nội/ngoại " | `HÀNG NỘI` |

Operator đính chính hai điểm. Chữ `F` trong `mnf.xlsx` nghĩa là FULL, không phải hàng ngoại. Hai cột AG và AH mang cùng một thông tin. AE "Cntr Class" không nằm trong yêu cầu nên vẫn để trống.

Quyết định này thay câu "các cột TOS khác để trống" của MC61 cho 6 cột trên. Bảng tiêu chí trong roadmap không sửa, để giữ nguyên mã băm đã duyệt. Căn cứ được ghi tại đây và trong hồ sơ review.

Đây là sửa lỗi cùng phạm vi WO_MC_TOS_EXPORT. Worker là Sonnet 5.5 effort high. Orchestrator Opus 5.5 review.

Kết quả: worker hoàn thành phần giá trị cố định. Reviewer đưa 6 file từ CRLF về LF, chạy 348 ca đạt, và kiểm luồng FF2643S thật đúng 6 giá trị trên 297 dòng. File thử là `Manifest/Test/FF2643S_APP_TEMPLATE_DOI_BL_v2.xlsx`. Chưa commit, chưa build EXE.

### MC64: commit 490f409, push và dựng EXE (Haiku 5.5)

Ngày 26-11-2026, operator yêu cầu commit, push và dựng EXE. Mô hình được đặt thành Haiku 5.5 cho lượt này.

- Commit `490f409` (ghi thẳng mẫu import TOS và giá trị cố định R, S, T, U, AF, AH). Đã push fast-forward `b62c509..490f409`. Remote và local cùng ở `490f409`.
- Kiểm trước commit: 348 test đạt, kiểm tra phát hành đạt, catalog đạt, activation CURRENT_ASSESSED, gate pre-commit PASS 7/7.
- Không đưa vào commit: `Manifest/`, file dữ liệu nghiệp vụ, và thư mục chưa theo dõi `Manifest Cleaner v2.0/`.
- EXE dựng bằng `BUILD_EXE.cmd` và `BUILD_ONEFILE.cmd`. Mỗi lần chạy 348 test đạt trước khi đóng gói.
  - `dist/ManifestCleaner/ManifestCleaner.exe`, SHA-256 `c570e80e85a6f5a9a3889dc004190b929270890e3b7de7fa3bd262da7231bbe2`.
  - `dist/onefile/ManifestCleaner.exe`, SHA-256 `55db0d56d975a6d0a9ac9fc2c804cbda7dca3095709b37ed8d8520ad57bab9a7`.
  - Cả hai mở cửa sổ "Manifest Cleaner 1.2.7" (8,1 giây và 5,3 giây), đóng bình thường, không còn tiến trình.
- Bản thư mục lại xóa `recent_files.json` của operator. File đã được khôi phục từ bản sao, giống hệt. Bản một file không bị ảnh hưởng.
- Chưa kiểm: xuất Excel và import file có giá trị cố định vào TOS. Chưa kiểm trên máy Cảng. Excel thật chưa được mở trong môi trường này.

Còn mở: operator import thử `Manifest/Test/FF2643S_APP_TEMPLATE_DOI_BL_v2.xlsx` vào TOS. Reviewer độc lập cho MC3 và MC64 chưa có.


## MC2 VIMC SOC repair, 29-11-2026

- INTAKE. Operator asked to clear activation and fix the missed SOC declared in a supplied VIMC manifest. R2. The data and derived output stay local. Prior TOS next move is preserved in the previous state above and resumes after this bounded repair returns for review.
- DESIGN. Reuse the VIMC adapter's B/L total confirmation, existing SVM/VMC map, and row evidence preview. A summary must never act as a forward scope heading. Allow comma and omitted F/E in a structured single-size owner total. For the witnessed 20GP summary / 20DC detail pair, require the same container's separate, consistent 20GP MARKS evidence. Derive ownership only, preserving F/E, source size, and the current 47-column TOS format.
- SPEC. The exact reported case must change one output from VMC to SVM and retain the summary's sheet/row/column/line on that record. The match requires a unique B/L total after all eligible detail, exact unique container count, corroborated size, and compatible explicit owner and F/E where present. Conflicts, wrong quantity or size, and nontrailing totals must not assign SOC. Test positive and negative examples using synthetic rows, then independently compare the real replay and saved TOS workbook against baseline.
- WORK_ORDER. Apply the existing authorized [compatibility packet](../../docs/work_orders/WO_MC_LEGACY_COMPAT.md), narrowing to MC51 and MC54. No changes to its approved bytes, broader carrier work, old 16-column output, public release or Port import. Worker writes the VIMC adapter and tests. Session steward records continuity and review. Local Windows build goes in a separate dist folder. Base 299ead3. The review records material file hashes for the working-tree patch and EXE. The material commit marker remains pending.
- Activation. Restoring the UTF-8 BOM reproduced the existing receipt SHA-256 while preserving the decoded manifest. The trusted doctor passed 29/29 and pre-dispatch passed 7/7 for the existing packet. Independent read-only reviewer confirmed the byte identity and scope. No new activation decision was issued.
- BUILD acknowledgment. Current Core 5e31218cb0942839d075a324f8696e84b004d7ee, CORE_ONLY and PINNED_CORE, trần R2, live evidence YES for governance claims. Same active handoff, no parked checkpoint. Local role ORCHESTRATOR, with SPEC_AUTHOR and WORK_ORDER_AUTHOR duties above. Dispatch work to an IMPLEMENTATION_WORKER, with independent REVIEWER after return.
- REVIEW acknowledgment. The independent reviewer received the Sol 6.2 Medium worker patch and the trusted worker-return gate passed 7/7. The reviewer owns local workbook replay, full regression and Windows build verification.
- REVIEW result. The final worker patch passed all 352 tests. The real workbook retained 152 rows, and one operator value changed to SVM. The new one-file EXE reproduced the count and exported the same 47-column TOS data as the source run. The [review record](../../docs/reviews/MC2_VIMC_SOC_REVIEW.md) records exact file hashes and checks. Local material remains in REVIEW. Port-machine and TOS acceptance remain at the existing operator checkpoint.


### Operator correction on 20-foot dry sizes and SOC punctuation

- INTAKE. Operator confirmed that 20GP and 20DC both mean 20-foot dry and identified the period after SOC as another input variation to support.
- Causal review. The first repair proved the supplied workbook and its undotted S184 line, but required an extra MARKS declaration for one direction of the size pair. Its whole-line grammar required SOC/COC without a period. Those two restrictions explain why equivalent sizes without MARKS and a dotted ownership token need separate regression cases. Preserve the earlier verified artifact as baseline.
- DESIGN and SPEC. Compare 20GP and 20DC symmetrically as one size class when establishing ownership from a VIMC total. The class permits the usual apostrophe and spacing in summary text without changing recorded size or F/E. Missing MARKS does not prevent matching this size pair, while contradictory MARKS still requires review. Accept a period after SOC or COC in a structured total and retain the text exactly as supplied. Keep unique-count, order, B/L, conflicting ownership and explicit status checks.
- WORK_ORDER. Same authorized WO_MC_LEGACY_COMPAT packet, VIMC and MC51/MC54, R2. The worker scope is the VIMC adapter and synthetic VIMC tests. Root reviews the production sample locally, reruns the suite and verifies a separate Windows EXE. Current TOS format and acceptance checkpoint apply.
- BUILD acknowledgment. Core 5e31218cb0942839d075a324f8696e84b004d7ee, CORE_ONLY/PINNED_CORE, live evidence YES for governance claims, no parked checkpoint. The orchestrator holds spec and work-order duties. Implementation goes to the existing worker and review remains independent.
- REVIEW acknowledgment. The worker returned the revised code and synthetic cases. Trusted worker-return passed 7/7, and the independent reviewer reproduced the behavior from the local source workbook and dotted synthetic cases.
- REVIEW result. The 355-test suite passed. The separate Windows build exported SVM for both dotted dry aliases and VMC for the mismatched size. The business XLS replay retained the same 152-row TOS output as the first repair. Material hashes and the EXE path are in the existing review record. The local patch stays in REVIEW and the existing TOS acceptance checkpoint remains open.

### 2026-11-29 — three-carrier parser audit

ORCHESTRATOR/REVIEWER rehydrated the active REVIEW state and the pinned Core at 5e31218c. BOOTSTRAP_MIGRATION_PENDING. The operator requested a read-only review of fixed recognition rules, defaults and layout assumptions across VIMC, VOSCO and VINAFCO. Finite verification used disposable synthetic workbooks. Reproductions, source locations, control cases and proposed repair order are in `docs/reviews/CARRIER_PARSER_AUDIT_2026-11-29.md`. Findings are open. The audited application and previous EXE remain at the preceding revision.

### 2026-11-30 — three-carrier audit repair

INTAKE/DESIGN/SPEC. Operator authorized repair of the three-carrier audit. Keep source coordinates, prevent silent export of conflicts or lost candidates, recognize equivalent declared dry sizes and preserve positive zero-padded seals. Ambiguous new syntax requires review. Validate the report's paired controls, existing regressions and local manifest. No business workbook changes.
WORK_ORDER/BUILD acknowledgment. ORCHESTRATOR holds SPEC_AUTHOR and WORK_ORDER_AUTHOR duties. Existing WO_MC_LEGACY_COMPAT covers MC51–54, carrier modules, shared workbook reader and focused tests. Three workers own separate carrier slices. VINAFCO worker also owns shared EMPTY and seal reading. Root independently reviews and verifies local packaging. Core 5e31218c, R2, live governance evidence YES, no parked checkpoint. BOOTSTRAP_MIGRATION_PENDING.

REVIEW acknowledgment. Three independent carrier implementation slices returned under the MC2 work order. Root assumed REVIEWER for code, export and packaging checks. Reviewer-local display repair adds Vietnamese titles for newly surfaced ownership and layout issues. The previous causal audit is linked above. Corrections during review covered mixed-size B/L totals and Excel's native BIFF8 negative-format escape.
Independent local review passed 372 tests, native XLS and XLSX seal round trips, 12 synthetic cases and the unchanged 152-row MB2640S export. The separately packaged EXE was verified against source and exercised in Windows. See the three-carrier audit for the artifact fingerprint. Review remains open for Port acceptance.

COMMIT_STEWARD acknowledgment. Operator authorized GitHub push to CVF-Ecosystem/Manifest_Cleaner. Publish the source, tests, review records and the reconciled CVF pin and activation receipt. Retain Port acceptance in REVIEW. BOOTSTRAP_MIGRATION_PENDING.

## 2026-12-03 — NSG2640S, bounded MC51/MC54 application

CVF Agent Declaration. Manifest_Cleaner, Core ../.Controlled-Vibe-Framework-CVF at 5e31218cb0942839d075a324f8696e84b004d7ee, project REVIEW, R2, live governance evidence required YES, ORCHESTRATOR. Active handoff is this file. The standing MC61–MC64 review and port checkpoint remain open. BOOTSTRAP_MIGRATION_PENDING. Operator approved project-only repin with independent review; evidence: docs/reviews/activation-repin/assessment.json.

INTAKE/DESIGN/SPEC: operator confirms that the empty reefers with 40RE in detail, 40RF in MARKS and a matching count by size in the bill total are 40RF. Keep literal source and warning; do not loosen unrelated type conflicts. Preserve a slash-delimited MARKS seal verbatim, including leading zeros. Group truly missing declarations for review; only source-backed F/E or weight may be exported. Reconcile trailing operator totals, and compare the actual packaged output. Acceptance is a 154-row local source replay with targeted regressions, review save/reopen, export and independent review. Do not send operational data externally.
WORK_ORDER: same local VIMC compatibility and EXE paths under WO_MC_LEGACY_COMPAT MC51/MC54. Pre-dispatch checked after repin. Bounded BUILD: Sol implementation worker (reefer/ownership), Terra implementation worker (MARKS/seal/required-field validation), Sol independent reviewer. Orchestrator integrates and verifies. No deployment or remote push.

Operator clarification during BUILD (2026-12-03): export the recognized VIMC MARKS-only triple as declared, leave absent F/E, weight, goods and cargo classification blank, and warn to recheck with the carrier where operationally significant. This updates the acceptance contract for this specific source layout; it does not assert SGPTOS acceptance of blank fields. See ADAPTER_CONTRACT.md.

REVIEW: independent Sol reviewed the parser and exported rows; reviewer-local correction covers conflicting MARKS sizes. 361 tests passed. Source, packaged GUI handlers and local export agree on 154 rows, zero errors, three warnings. Previous 41-error screenshot build unknown. CLOSER and COMMIT_STEWARD: bounded local 1.2.8 delivery under MC51/MC54, evidence in docs/reviews/LEGACY_COMPAT_REVIEW.md, operator files and EXE local only. The existing MC3/MC64 roadmap checkpoint remains open.

Integration acknowledgment. The operator requested reconciliation and push to main. Both parent repairs remain in scope under MC51/MC54. COMMIT_STEWARD owns the push after independent review and the combined test suite. No Port import has been performed for NSG2640S.

Merge REVIEW accepted after 385 combined tests and the independent source-to-export replay. The local release check covers 157 kit entries. Preserve both parent commits when pushing the integrated result. SGPTOS acceptance remains with the operator.
