#! /bin/bash

## RUN THIS SCRIPT AFTER ALL DIPLOMAS HAVE BEEN GENERATED !! ##

## The procedure for diploma generation (start_script.sh in every folder 
# diplomas-bgschool-* stores them in a PDF folder.)

# Use _THIS SCRIPT_ to copy the PDF folders with ready diplomas to UPLOAD folder.
# Then you can upload them from UPLOAD folder to Google Suite at one step only


for i in {1..12}; do 
   if [[ -d diplomas-bgschool-present/$i-grade/PDF-PRESENT-$i-grade ]]; then 
       cp -rf diplomas-bgschool-present/$i-grade/PDF-PRESENT-$i-grade UPLOAD/
       echo "PDF $i-grade-PRESENT COPIED!"
   else
       echo "PDF $i-grade-PRESENT not found!"
   fi
done


for i in {1..12}; do 
   if [[ -d diplomas-bgschool-stavanger/$i-grade/PDF-STAVANGER-$i-grade ]]; then 
       cp -rf diplomas-bgschool-stavanger/$i-grade/PDF-STAVANGER-$i-grade UPLOAD/
       echo "PDF $i-grade-STAVANGER COPIED!"
   else
       echo "PDF $i-grade-STAVANGER not found!"
   fi
done


for i in {1..12}; do 
   if [[ -d diplomas-bgschool-distant/$i-grade/PDF-DISTANT-$i-grade ]]; then 
       cp -rf diplomas-bgschool-distant/$i-grade/PDF-DISTANT-$i-grade UPLOAD/
       echo "PDF $i-grade-DISTANT COPIED!"
   else
       echo "PDF $i-grade-DISTANT not found!"
   fi
done

echo "All diplomas copied to UPLOAD!"

