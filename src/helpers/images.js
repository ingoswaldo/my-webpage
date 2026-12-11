const images = import.meta.glob('../assets/images/*', {
    eager: true,
    import: 'default',
    query: '?url',
})

const responsiveImages = import.meta.glob('../assets/images/optimized/*', {
    eager: true,
    import: 'default',
    query: '?url',
})

export const getImageURL = (imageName) => {
    if (!imageName) return

    return images[`../assets/images/${imageName}`]
}

export const getImageSrcSet = (imageName) => {
    if (!imageName) return

    const imageStem = imageName.replace(/\.[^.]+$/, '')
    return [320, 640, 960, 1280]
        .map((width) => `${responsiveImages[`../assets/images/optimized/${imageStem}-${width}.webp`]} ${width}w`)
        .join(', ')
}
