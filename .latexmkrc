# latexmk config.
#   latexmk                  -> builds both versions: build/main_vi.pdf and build/main_en.pdf
#   latexmk main_vi.tex      -> Vietnamese version only
#   latexmk main_en.tex      -> English version only
use File::Path qw(make_path);

@default_files = ('main_vi.tex', 'main_en.tex');

$out_dir    = 'build';
$pdf_mode   = 1;
$pdflatex   = 'pdflatex -shell-escape -synctex=1 -interaction=nonstopmode -file-line-error %O %S';
$bibtex_use = 2;   # biblatex + biber

# \include{content/<lang>/...} writes build/content/<lang>/*.aux, and pdflatex does not create folders.
make_path("$out_dir/content/vi", "$out_dir/content/en");
# minted v3 finds the output folder through this variable.
$ENV{'TEXMF_OUTPUT_DIRECTORY'} = $out_dir;
