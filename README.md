# Muse Skills

Open-source skills for the Muse AI agent, maintained by a1652559728-tech.

## Skills

### x_post_reader
Read and interpret public X/Twitter posts and long-form articles without login or an API key, via the FxTwitter public mirror API.

```bash
python3 x_post_reader/scripts/xpost.py https://x.com/user/status/1234567890
```

### muse_active_learning
A self-learning workflow: when the agent hits a task it cannot do, it searches GitHub and public docs for solutions, verifies them safely, and distills what worked into a reusable skill.

## License

MIT
