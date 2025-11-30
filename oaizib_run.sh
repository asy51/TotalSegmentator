allowed=(
  patella.nii.gz
  tibia.nii.gz
  fibula.nii.gz
  subcutaneous_fat.nii.gz
  skeletal_muscle.nii.gz
  femur_left.nii.gz
  femur_right.nii.gz
  iliopsoas_left.nii.gz
  iliopsoas_right.nii.gz
  quadriceps_femoris_left.nii.gz
  quadriceps_femoris_right.nii.gz
  thigh_medial_compartment_left.nii.gz
  thigh_medial_compartment_right.nii.gz
  thigh_posterior_compartment_left.nii.gz
  thigh_posterior_compartment_right.nii.gz
  sartorius_left.nii.gz
  sartorius_right.nii.gz
)
# build a regex like: patella.nii.gz|tibia.nii.gz|...
allowed="$(printf "%s|" "${allowed[@]}")"
allowed="${allowed%|}"

for nifti in $(cat oaizib_nifti_paths.txt); do
    dstdir="$nifti"_totalsegmentator
    echo $dstdir
    mkdir $dstdir
    TotalSegmentator -i $nifti -o $dstdir --task appendicular_bones_mr
    TotalSegmentator -i $nifti -o $dstdir --task tissue_types_mr
    TotalSegmentator -i $nifti -o $dstdir --task total_mr
    TotalSegmentator -i $nifti -o $dstdir --task thigh_shoulder_muscles_mr

    # remove unrelated predictions
    for file in $dstdir/*; do
        if [[ "$allowed" != *"$(basename $file)"* ]]; then
            rm $file
        fi
    done
done