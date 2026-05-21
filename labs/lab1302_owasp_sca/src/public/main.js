document.addEventListener('DOMContentLoaded', () => {
  const button = document.getElementById('load-comments');
  const result = document.getElementById('api-result');

  button.addEventListener('click', async () => {
    result.replaceChildren();
    const response = await fetch('/api/comments');
    const comments = await response.json();

    comments.forEach((comment) => {
      const div = document.createElement('div');
      div.textContent = comment.comment;
      result.appendChild(div);
    });
  });
});

