# bnu-diplomas

## Step 1 :

Download all the files with word tables, class by class and per education form (present, distant and stavanger), from Google Suite to the three restective folders: `diplomas-bgschool-{distant,present,stavanger}/$i-grade/`. The first line of the script `./1_copy_tables_to_displomas-folders.sh` automatically does the download of the data from Google Disk to a folder called `Подготовка-за-дипломите-$year/diplomas-bgschool-$eduform-teachers/$i-grade/`.

```
./1_copy_tables_to_displomas-folders.sh
```

## Step 2:

Check (manually) if each folder `diplomas-bgschool-{distant,present,stavanger}` contains the folders X-grade. 

**Attention!!** The folders  `diplomas-bgschool-{distant,present,stavanger}` in this git **_REPO_** contain all the potential X-grade folders, from 1 ..12, as dummy folders and some of them may be empty (if the class does not exist). The download in **Step 1** contains the real X-grade folders filled in by teachers (the classes which really exist are in /Подготовка-за-дипломите-$year/diplomas-bgschool-$eduform-teachers/$i-grade/) and the download replaces the dummy X-grade folders in `diplomas-bgschool-{distant,present,stavanger}` by really existing X-grade folders for the current year coming from /Подготовка-за-дипломите-$year/diplomas-bgschool-$eduform-teachers/$i-grade/,

`cd` into each folder  `diplomas-bgschool-{distant,present,stavanger}` and run the script `main_start_script.sh`. This script will copy the script `start_script.sh` to each folder `XX-grade` and will run it. After the script  `start_script.sh` finishes, it gets deleted in the respective `XX-grade` directory.

## Step 3

The script `start_script.sh` pepares the GRADE (digit), runs the **MAIN WORKING SCRIPT**  `"$GRADE"-grade-python-script-tables-format.py`, cleans the PDF folders, moves the PDF files to the PDF directory and removes the docx versions.

## Step 4

Run the script `2_prepare_for_upload.sh`

The script copies the PDF folders with ready diplomas to UPLOAD folder. Then all diplomas can be upload them from UPLOAD folder to Google Suite at one step only
