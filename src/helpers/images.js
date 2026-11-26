const images = import.meta.glob('../assets/images/*', {
    eager: true,
    import: 'default',
    query: '?url',
})

export const getImageURL = (imageName) => {
    if (!imageName) return

    return images[`../assets/images/${imageName}`]
}
