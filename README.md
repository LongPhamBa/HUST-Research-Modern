# HUST Research Modern

Bộ mẫu trình chiếu 16:9 cho seminar, đọc bài báo và báo cáo tiến độ nghiên cứu. Phiên bản **1.1** có hai tông Red và Blue, dùng được với PowerPoint, LaTeX Beamer hoặc quy trình dựng slide từ JSON.

| PowerPoint Red · Ba đóng góp | Beamer Blue · Kết quả thực nghiệm |
| --- | --- |
| [![Ba thay đổi của OpenVLA-OFT](docs/images/red.png)](Preview/HUST_Modern_Red.pdf) | [![Bảng kết quả và ngoại lệ của PointZero](docs/images/blue.png)](Preview/Beamer_Blue.pdf) |

## Chọn bộ mẫu

| Mục đích | Red | Blue |
| --- | --- | --- |
| Tạo bài mới | [Mẫu POTX](PowerPoint/HUST_Modern_Red.potx) | [Mẫu POTX](PowerPoint/HUST_Modern_Blue.potx) |
| Chỉnh sửa 16 trang ví dụ | [PowerPoint](PowerPoint/HUST_Modern_Red.pptx) | [PowerPoint](PowerPoint/HUST_Modern_Blue.pptx) |
| Xem trước PowerPoint | [PDF](Preview/HUST_Modern_Red.pdf) | [PDF](Preview/HUST_Modern_Blue.pdf) |
| Đọc mã Beamer | [Red.tex](LaTeX/Red.tex) | [Blue.tex](LaTeX/Blue.tex) |
| Xem trước Beamer | [PDF](Preview/Beamer_Red.pdf) | [PDF](Preview/Beamer_Blue.pdf) |

Chọn **Code → Download ZIP** trên GitHub rồi giải nén để có đủ font, hình và mã nguồn. Khi mở tệp PowerPoint trên GitHub, chọn **Download raw file** để tải riêng.

## Bắt đầu

### PowerPoint

Cài bốn tệp TTF trong [LaTeX/fonts](LaTeX/fonts) nếu máy thiếu Lato. Mở mẫu POTX theo màu mong muốn, chọn **Home → New Slide** để xem 20 bố cục. Nhân đôi trang 5 hoặc 12 nếu cần giữ định dạng bảng. Lưu bài mới bên ngoài thư mục PowerPoint để công cụ Python tiếp tục sử dụng bản gốc.

### LaTeX Beamer

Mở [start.tex](LaTeX/start.tex). Chọn `color=red` hoặc `color=blue` trong `\usetheme[style=modern,color=red]{HUST}`. Giữ nguyên thư mục assets và fonts. Với TeX Live đầy đủ, chạy từ thư mục gốc của kho mã.

~~~sh
cd LaTeX
xelatex -halt-on-error start.tex
xelatex -halt-on-error start.tex
cd ..
~~~

Trên Overleaf, nén **nội dung** thư mục LaTeX thành một tệp ZIP, tải lên dự án mới, chọn XeLaTeX và đặt start.tex làm tài liệu chính.

### Python và AI agent

Đọc [AGENTS.md](AGENTS.md) trước khi soạn. Công cụ Python nhận một đề cương JSON và tạo cả PPTX lẫn mã Beamer. Không cần API để chạy công cụ. Dùng Python 3.10 trở lên. Ví dụ dưới đây chạy trên Windows PowerShell từ thư mục gốc.

~~~powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r Agent/requirements.txt
.\.venv\Scripts\python.exe Agent/test.py
.\.venv\Scripts\python.exe Agent/build.py Agent/brief.json --color Blue --out output/demo
~~~

Mở `output/demo/deck.pptx` hoặc biên dịch `output/demo/LaTeX/main.tex`. Mỗi lần chạy cần một thư mục đầu ra mới. Để soạn bài riêng, sao chép [brief.json](Agent/brief.json) vào thư mục local và chỉnh đường dẫn ảnh theo vị trí của tệp JSON.

- [Danh mục bố cục](Agent/catalog.json) mô tả các trường bắt buộc. [Bộ ví dụ](Agent/examples.json) minh họa 16 dạng trang tự động. Bốn bố cục PowerPoint còn lại dùng để soạn thủ công.
- [Hướng dẫn chi tiết](docs/USAGE.md) bao gồm macro, kiểm tra PDF và giới hạn của bộ dựng slide.
- [Lịch sử thay đổi](CHANGELOG.md) ghi lại các phiên bản.

## Thiết kế và giới hạn

Mỗi trang tập trung vào một câu hỏi hoặc kết quả. Hình, bảng và công thức chiếm vùng chính. Số liệu nổi bật đi cùng điều kiện đánh giá và ngoại lệ. Trang cuối giữ mảng HUST bên trái và dòng “Thank you!” bên phải.

Bản mẫu đã được kết xuất với LibreOffice Impress và XeLaTeX. Cần kiểm tra lần cuối trên máy trình chiếu, nhất là khi thay font hoặc chèn video. Chỉ biên dịch biểu thức TeX từ nguồn tin cậy.

## Nguồn và quyền sử dụng

Đây là bản tùy biến phục vụ nghiên cứu, chưa được HUST xác nhận là mẫu chính thức. [Ghi chú nguồn](docs/USAGE.md#nguồn-và-phạm-vi-kiểm-tra) nêu rõ tài liệu minh họa. Font Lato đi kèm [giấy phép OFL](LaTeX/fonts/OFL.txt). Logo, hình nghiên cứu và các tài nguyên bên thứ ba thuộc chủ sở hữu tương ứng. Kho mã chưa áp dụng giấy phép chung.
