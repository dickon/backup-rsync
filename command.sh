
count=0
MAX_RETRIES=100
while [ $count -lt $MAX_RETRIES ]; do
  echo "Attempt $((count+1))..." 
  sudo rsync --delete --exclude \*.sps --exclude \*.db --exclude \*.pptx \
    -rvaP / root@home.dickonreed.com:/mnt/990pro/mac-bad \
    --exclude "System/Volumes/Data/Users/dickon/Library/CloudStorage/OneDrive-Personal/Bun and Bee Factorio speedrun Guide v2.39.pptx" --ignore-errors --partial \
    --inplace --whole-file --exclude \*.dll --exclude \*.exe --exclude \*.vhdx --exclude \*.raw --exclude \*.mdat \
    --exclude "User Data" --exclude NVIDIA --exclude \*.wav --exclude "Connor and Christina All" \
    --exclude "Code Cache" \
    --exclude Applications \
    --exclude CommandLineTools \
    --exclude com.apple.coresymbolicationd \
    --exclude Caches \
    --exclude OneDrive.noindex \
    --exclude OneDrive-Personal \
    --stats --exclude /proc --exclude Steam --exclude Temp && break
  echo "Rsync failed; retrying in ten minutes"
  sleep 600
  ((count++))
done

