# Plant Disease Datasets Guide

This document provides information about the open-source datasets available for training the plant disease detection model.

## Available Datasets

### 1. PlantVillage Dataset
- **Size**: ~2.8GB
- **Classes**: 38 disease classes
- **Crops**: Tomato, Potato, Pepper, Corn
- **Format**: JPG images
- **Source**: [PlantVillage](https://plantvillage.org/datasets)
- **GitHub**: [spMohanty/PlantVillage-Dataset](https://github.com/spMohanty/PlantVillage-Dataset)

**Classes included:**
- Tomato: Early Blight, Late Blight, Healthy, Leaf Mold, Powdery Mildew, Septoria Leaf Spot, Spider Mites, Target Spot, Yellow Leaf Curl Virus
- Potato: Early Blight, Late Blight, Healthy
- Pepper: Bacterial Spot, Healthy
- Corn: Common Rust, Gray Leaf Spot, Healthy, Northern Leaf Blight

### 2. PlantDoc Dataset
- **Size**: ~1.2GB
- **Classes**: 30 disease classes
- **Crops**: Tomato, Corn, Soybean, Wheat
- **Format**: JPG images
- **Source**: [prasunroy/plantdoc](https://github.com/prasunroy/plantdoc)

**Features:**
- Real-world field images
- Multiple lighting conditions
- Various backgrounds
- High-quality annotations

### 3. Rice Disease Dataset
- **Size**: ~800MB
- **Classes**: 6 disease classes
- **Crops**: Rice
- **Format**: JPG images
- **Source**: [Kaggle](https://www.kaggle.com/datasets/minhhuy2810/rice-diseases-image-dataset)

**Classes:**
- Bacterial leaf blight
- Brown spot
- Healthy
- Leaf blast
- Leaf scald
- Narrow brown spot

### 4. Maize Disease Dataset
- **Size**: ~500MB
- **Classes**: 4 disease classes
- **Crops**: Maize/Corn
- **Format**: JPG images
- **Source**: [Kaggle](https://www.kaggle.com/datasets/smaranjitghosh/corn-or-maize-leaf-disease-dataset)

**Classes:**
- Common Rust
- Gray Leaf Spot
- Healthy
- Northern Leaf Blight

### 5. Apple Disease Dataset
- **Size**: ~1GB
- **Classes**: 4 disease classes
- **Crops**: Apple
- **Format**: JPG images
- **Source**: [Kaggle](https://www.kaggle.com/datasets/balabaskar/apple-leaf-disease-dataset)

**Classes:**
- Apple Scab
- Apple Cedar Rust
- Healthy
- Multiple Diseases

## Quick Start Guide

### 1. Setup Dataset Structure

```bash
# Download and setup dataset structure
python download_datasets.py --dataset plant_village --prepare

# List available datasets
python download_datasets.py --help
```

### 2. Download Actual Images

After running the setup script, you'll have the directory structure ready. Download actual images from the sources:

#### For PlantVillage:
```bash
# Option 1: Download from GitHub
git clone https://github.com/spMohanty/PlantVillage-Dataset.git

# Option 2: Download from Kaggle
kaggle datasets download -d emmarex/plantvillage-dataset
```

#### For Kaggle Datasets:
```bash
# Install kaggle API first
pip install kaggle

# Download datasets
kaggle datasets download -d minhhuy2810/rice-diseases-image-dataset
kaggle datasets download -d smaranjitghosh/corn-or-maize-leaf-disease-dataset
kaggle datasets download -d balabaskar/apple-leaf-disease-dataset
```

### 3. Organize Images

Place downloaded images in the appropriate class directories:

```
data/datasets/plant_village/
├── Tomato_Early_blight/
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ...
├── Tomato_healthy/
│   ├── image1.jpg
│   └── ...
└── ...
```

### 4. Prepare Training Data

```bash
# Prepare dataset for training (creates train/val/test splits)
python download_datasets.py --dataset plant_village --prepare
```

### 5. Train Model

```bash
# Train the model
python train_model.py --dataset plant_village --epochs 50

# With custom parameters
python train_model.py --dataset plant_village --epochs 100 --batch-size 64 --learning-rate 0.0001
```

## Dataset Requirements

### Image Quality
- **Minimum resolution**: 224x224 pixels
- **Recommended resolution**: 256x256 pixels or higher
- **Format**: JPG, JPEG, PNG
- **Quality**: Clear, focused images with visible disease symptoms

### Dataset Balance
- **Minimum images per class**: 100
- **Recommended images per class**: 500+
- **Class balance**: Try to maintain reasonable balance (max 5:1 ratio)

### Content Guidelines
- Include both healthy and diseased samples
- Show clear disease symptoms
- Vary lighting conditions
- Include different growth stages
- Multiple angles when possible

## Data Augmentation

The training pipeline includes automatic data augmentation:

- **Rotation**: ±15 degrees
- **Horizontal flip**: 50% probability
- **Brightness adjustment**: ±20%
- **Contrast adjustment**: ±20%
- **Zoom**: ±10%

## Custom Datasets

### Adding Your Own Dataset

1. **Create directory structure:**
   ```bash
   mkdir -p data/datasets/my_dataset
   cd data/datasets/my_dataset
   ```

2. **Create class directories:**
   ```bash
   mkdir healthy disease_1 disease_2
   ```

3. **Add images to appropriate directories**

4. **Update dataset manager** (optional):
   Add your dataset info to `app/data/dataset_manager.py`

5. **Prepare for training:**
   ```bash
   python -c "
   from app.data.dataset_manager import get_dataset_manager
   dm = get_dataset_manager()
   dm.prepare_training_data('my_dataset')
   "
   ```

### Dataset Validation

Validate your dataset before training:

```bash
python app/data/preprocessing.py data/datasets/my_dataset
```

## Model Performance

### Expected Accuracy by Dataset Size

| Images per class | Expected Validation Accuracy |
|------------------|----------------------------|
| 100-500          | 70-80%                     |
| 500-1000         | 80-85%                     |
| 1000-5000        | 85-90%                     |
| 5000+            | 90%+                       |

### Training Tips

1. **Start small**: Begin with a subset of data to test the pipeline
2. **Monitor overfitting**: Use validation loss to detect overfitting
3. **Experiment with augmentation**: Adjust augmentation parameters
4. **Class balance**: Address severe class imbalance
5. **Transfer learning**: Consider using pre-trained models for better performance

## Troubleshooting

### Common Issues

1. **"No images found"**
   - Check file paths and extensions
   - Verify images are in correct directories
   - Ensure images are not corrupted

2. **"Out of memory"**
   - Reduce batch size
   - Use smaller image size
   - Use GPU with more memory

3. **"Poor accuracy"**
   - Check dataset quality
   - Increase training epochs
   - Add more data
   - Try data augmentation

4. **"Model not saving"**
   - Check directory permissions
   - Ensure sufficient disk space
   - Verify model directory exists

## Data Sources

### Academic Datasets
- **PlantVillage**: Research-grade dataset with controlled conditions
- **PlantDoc**: Real-world field images
- **Kaggle**: Various competition datasets

### Commercial Data Sources
- **Roboflow**: Curated datasets with annotations
- **Scale AI**: High-quality annotation services
- **Appen**: Crowdsourced data collection

### Data Collection Tips

1. **Field Photography**
   - Use consistent lighting
   - Include scale reference
   - Capture multiple angles
   - Document metadata

2. **Quality Control**
   - Remove blurry images
   - Check for duplicates
   - Verify labels
   - Balance classes

3. **Annotation Guidelines**
   - Clear disease definitions
   - Multiple expert reviewers
   - Consistent labeling
   - Quality assurance process

## License Information

Always check the license terms for each dataset:

- **PlantVillage**: Creative Commons BY-SA 4.0
- **PlantDoc**: MIT License
- **Kaggle datasets**: Varies by dataset
- **Custom datasets**: Your own license terms

## Support

For dataset-related issues:
1. Check the dataset documentation
2. Review the troubleshooting section
3. Validate your dataset structure
4. Test with a small sample first

Remember: The quality of your trained model depends heavily on the quality and diversity of your training data!
