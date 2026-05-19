#! /bin/bash


for i in {1..12}; do
       if [[ -f "$i-grade/$i-grade-data-table-word.docx" ]] ; then
          echo "========  Class $i-grade exists  ====== "
          cp start_script.sh $i-grade
          cd $i-grade
          /bin/bash start_script.sh
          rm start_script.sh
          cd ..
       else
          echo " >>>>>>>  Class $i-grade does not exist  <<<<<<"
       fi
done
